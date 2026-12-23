"""Read and validate the literature catalog without network access."""

from dataclasses import dataclass
from datetime import date
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
import yaml


CATEGORIES = {
    "representation": "Expression Representation and Equivalence",
    "search": "Expression Generation and Search",
    "priors": "Prior Knowledge, Constraints and Interaction",
    "selection": "Parameter Estimation and Model Selection",
    "evaluation": "Benchmarks, Theory and Surveys",
    "structured": "Structured Equation Discovery",
    "related": "Related Work",
}
KINDS = {"conference", "journal", "workshop", "preprint", "submission"}
TYPES = {"method", "benchmark", "survey", "theory", "analysis", "software"}
URLS = {"paper_url", "code_url", "dataset_url", "project_url", "source_url", "pretraining_url"}
REQUIRED = {
    "id",
    "title",
    "authors",
    "publication_year",
    "venue",
    "status",
    "paper_type",
    "primary_category",
    "tags",
    "llm_roles",
    "arxiv",
    "doi",
    "preprint_year",
    "revised",
    "paper_url",
    "code_url",
    "dataset_url",
}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
ARXIV = re.compile(r"(\d{4}\.\d{4,5})(?:v\d+)?", re.I)
DOI = re.compile(r"10\.\d{4,9}/[^\s]+", re.I)
MARKDOWN = MarkdownIt("commonmark").enable("table")


class MetadataLoader(yaml.SafeLoader):
    """Disallow silent replacement of duplicate YAML keys."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value) or not all(isinstance(k, str) for k in mapping):
            raise ValueError("duplicate or non-string metadata key")
        return mapping


def split_note(text):
    """Return the unchanged YAML envelope and the Markdown including the H1."""
    head, separator, body = text.removeprefix("\ufeff").partition("\n---\n")
    if not head.startswith("---\n") or not separator:
        raise ValueError("expected YAML front matter delimited by ---")
    return head + separator, body


def valid_url(value):
    if not isinstance(value, str) or re.search(r"[\s<>|\\]", value):
        return False
    try:
        parsed = urlsplit(value)
        host = parsed.hostname
        if parsed.scheme not in ("http", "https") or not host or parsed.username is not None:
            return False
        if parsed.port == 0:
            return False
        if host.lower().rstrip(".") in {"github.com", "www.github.com"}:
            return bool(unquote(parsed.path).strip("/. "))
        return True
    except ValueError:
        return False


def normalize_title(title):
    normalized = unicodedata.normalize("NFKC", title).casefold()
    return "".join(c for c in normalized if c.isalnum())


def validate(m):
    if not isinstance(m, dict):
        raise ValueError("expected a mapping")
    missing = REQUIRED - m.keys()
    extra = m.keys() - REQUIRED - URLS - {"submission_year"}
    if missing or extra:
        raise ValueError(f"missing {sorted(missing)}; unknown {sorted(extra)}")
    for key in ("id", "title", "venue", "status", "paper_type", "primary_category"):
        if not isinstance(m[key], str) or not m[key].strip() or "\n" in m[key]:
            raise ValueError(f"invalid {key}")
    if not SLUG.fullmatch(m["id"]) or not normalize_title(m["title"]):
        raise ValueError("invalid id or title")
    for key, choices in (("primary_category", CATEGORIES), ("paper_type", TYPES), ("status", KINDS)):
        if m[key] not in choices:
            raise ValueError(f"unknown {key}: {m[key]}")
    for key in ("authors", "tags", "llm_roles"):
        items = m[key]
        if not isinstance(items, list) or any(not isinstance(x, str) or not x.strip() for x in items):
            raise ValueError(f"invalid {key} list")
        if key != "authors" and (
            len(set(items)) != len(items) or any(not SLUG.fullmatch(x) for x in items)
        ):
            raise ValueError(f"invalid or repeated {key}")
    if not m["tags"]:
        raise ValueError("tags cannot be empty")
    for key in ("publication_year", "preprint_year", "submission_year"):
        year = m.get(key)
        if year is not None and (type(year) is not int or not 1800 <= year <= 2999):
            raise ValueError(f"invalid {key}")
    published = m["status"] not in {"submission", "preprint"}
    if published != (m["publication_year"] is not None) or not display_year(m):
        raise ValueError("inconsistent year and status")
    if m["status"] == "preprint" and not m["preprint_year"]:
        raise ValueError("missing preprint_year")
    if m["revised"] is not None:
        revision = date.fromisoformat(str(m["revised"]))
        if m["preprint_year"] and revision.year < m["preprint_year"]:
            raise ValueError("revision before preprint")
    for key in URLS:
        if (key == "paper_url" or m.get(key) is not None) and not valid_url(m[key]):
            raise ValueError(f"invalid or placeholder {key}")
    for key, pattern in (("doi", DOI), ("arxiv", ARXIV)):
        if m[key] is not None and (not isinstance(m[key], str) or not pattern.fullmatch(m[key])):
            raise ValueError(f"invalid {key}")
    if m["arxiv"]:
        prefix = m["arxiv"][:4]
        # Announcement months can differ from submission dates (e.g. 2401.00282).
        if not 1 <= int(prefix[2:]) <= 12:
            raise ValueError("invalid arxiv month")
    if m["doi"] and m["doi"].lower().startswith("10.48550/arxiv."):
        raise ValueError("store the arXiv identifier in arxiv, not as a publication DOI")
    url = urlsplit(m["paper_url"])
    if url.hostname in {"doi.org", "dx.doi.org"}:
        if unquote(url.path[1:]).casefold() != (m["doi"] or "").casefold():
            raise ValueError("paper_url disagrees with doi")
    if url.hostname in {"arxiv.org", "www.arxiv.org"}:
        identifier = url.path.split("/")[-1].removesuffix(".pdf")
        if not m["arxiv"] or re.sub(r"v\d+$", "", identifier) != ARXIV.fullmatch(m["arxiv"])[1]:
            raise ValueError("paper_url disagrees with arxiv")


def display_year(m):
    return m["publication_year"] or m["preprint_year"] or m.get("submission_year")


@dataclass
class Paper:
    path: Path
    meta: dict
    body: str


def parse_paper(path, text):
    header, body = split_note(text)
    metadata = yaml.load(header[4:-4], Loader=MetadataLoader)
    validate(metadata)
    if body.lstrip().partition("\n")[0] != "# " + metadata["title"]:
        raise ValueError("H1 must match title")
    if sum(t.type == "heading_open" and t.tag == "h1" for t in MARKDOWN.parse(body)) != 1:
        raise ValueError("expected one H1")
    return Paper(path, metadata, body)


def read_paper(path):
    return parse_paper(path, path.read_text(encoding="utf-8-sig"))


def load_catalog(root):
    seen = {}
    papers = []
    errors = []
    for path in sorted((root / "papers").rglob("*.md")):
        try:
            paper = read_paper(path)
        except (ValueError, OSError, yaml.YAMLError) as exc:
            errors.append(f"{path.name}: {exc}")
            continue
        papers.append(paper)
        m = paper.meta
        identities = {
            "id": m["id"],
            "title": normalize_title(m["title"]),
            "doi": (m["doi"] or "").casefold(),
            "arxiv": ARXIV.fullmatch(m["arxiv"])[1] if m["arxiv"] else None,
            "paper_url": m["paper_url"].rstrip("/"),
        }
        for key, value in identities.items():
            if value and (key, value) in seen:
                errors.append(f"{path.name}: duplicate {key} with {seen[key, value]}")
            seen[key, value] = path.name
    if errors:
        raise ValueError("\n".join(errors))
    if not papers:
        raise ValueError("no paper notes found")
    return sorted(
        papers, key=lambda p: (-display_year(p.meta), p.meta["title"].casefold(), p.meta["id"])
    )


def markdown_targets(text):
    """Collect parsed Markdown links (including references) and inline HTML sources."""
    links, anchors = [], set()
    tokens = MARKDOWN.parse(text)
    for pos, token in enumerate(tokens):
        if token.type == "heading_open":
            title = tokens[pos + 1].content.lower()
            slug = re.sub(r"[^\w -]", "", title).replace(" ", "-")
            original, count = slug, 0
            while slug in anchors:
                count += 1
                slug = f"{original}-{count}"
            anchors.add(slug)
        for part in token.children or [token]:
            if part.type in {"image", "link_open"}:
                links.append(part.attrGet("src" if part.type == "image" else "href"))
            if part.type in {"html_inline", "html_block"}:
                links.extend(re.findall(r"""(?:href|src)=["']([^"']+)["']""", part.content, re.I))
                anchors.update(re.findall(r"""(?:name|id)=["']([^"']+)["']""", part.content, re.I))
    return links, anchors


def check_links(root, papers, readme):
    """Check repository-relative destinations and heading fragments, never HTTP."""
    root = root.resolve()
    documents = {p.path.resolve(): p.body for p in papers}
    documents[root / "README.md"] = readme
    for path in root.glob("*.md"):
        if path not in documents:
            documents[path] = path.read_text(encoding="utf-8-sig")
    parsed = {path: markdown_targets(source) for path, source in documents.items()}
    errors = []
    for path, (links, _) in parsed.items():
        for link in links:
            try:
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    if url.scheme != "mailto" and not valid_url(link):
                        raise ValueError("invalid external URL")
                    continue
                dest = (path.parent / unquote(url.path)).resolve() if url.path else path
                dest.relative_to(root)
                if not dest.exists() or (not url.path and not url.fragment):
                    raise ValueError("missing destination")
                # Compare actual spellings even on case-insensitive filesystems.
                if url.path:
                    current = path.parent
                    for segment in Path(unquote(url.path)).parts:
                        if segment != ".." and not any(x.name == segment for x in current.iterdir()):
                            raise ValueError("path case mismatch")
                        current = (current / segment).resolve()
                if url.fragment and dest in parsed and unquote(url.fragment) not in parsed[dest][1]:
                    raise ValueError("unknown heading")
            except (ValueError, OSError) as exc:
                errors.append(f"{path.name}: {link} ({exc})")
    if errors:
        raise ValueError("\n".join(errors))
