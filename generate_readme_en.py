"""Render deterministic topic and cross-cutting views from validated notes."""

from collections import Counter
from urllib.parse import quote

from catalog import CATEGORIES, display_year

START = "<!-- catalog:start -->"
END = "<!-- catalog:end -->"


def cell(text):
    return text.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def link(label, url):
    if not url:
        return "-"
    return f"[{cell(label)}]({url.replace('(', '%28').replace(')', '%29')})"


def statistics(papers):
    counts = Counter(p.meta["primary_category"] for p in papers)
    lines = [
        f"**{len(papers)} unique {'paper' if len(papers) == 1 else 'papers'}** · "
        f"{sum(bool(p.meta['code_url']) for p in papers)} with code links · "
        f"{sum(bool(p.meta['dataset_url']) for p in papers)} with data links.",
        "",
        "| Primary topic | Papers |",
        "| --- | ---: |",
    ]
    for key, name in CATEGORIES.items():
        slug = name.lower().replace(",", "").replace(" ", "-")
        lines.append(f"| [{name}](#{slug}) | {counts[key]} |")
    return lines


def table(papers, root, *, roles=False):
    if not papers:
        return ["No entries yet."]
    column = "LLM role" if roles else "Method / Tags"
    lines = [
        f"| Year | Venue | Paper | {column} | Note | Code | Data |",
        "| ---: | --- | --- | --- | --- | --- | --- |",
    ]
    for paper in papers:
        m = paper.meta
        path = quote(paper.path.relative_to(root).as_posix())
        venue = m["venue"]
        if m["status"] == "submission":
            venue += " (submission)"
        tags = m["llm_roles" if roles else "tags"]
        cells = [
            str(display_year(m)),
            cell(venue),
            link(m["title"], m["paper_url"]),
            ", ".join(tags),
            link("Note", path),
            link("Code", m["code_url"]),
            link("Data", m["dataset_url"]),
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def render(papers, root):
    lines = ["## Paper Statistics", "", *statistics(papers), "", "## Paper Index by Research Topic"]
    for key, name in CATEGORIES.items():
        selected = [p for p in papers if p.meta["primary_category"] == key]
        lines.extend(["", f"### {name}", "", *table(selected, root)])
    llm = [p for p in papers if p.meta["llm_roles"] and p.meta["primary_category"] != "related"]
    data = [p for p in papers if p.meta["dataset_url"] or p.meta["paper_type"] == "benchmark"]
    lines.extend(
        [
            "",
            "## LLM for Symbolic Regression",
            "",
            "Roles refer to the discovery or evaluation protocol, including explicitly labeled vision-language generation. General-purpose "
            "LLM frameworks are listed under Related Work.",
            "",
            *table(llm, root, roles=True),
            "",
            "## Benchmarks and Datasets",
            "",
            "Benchmark papers and other studies with linked data. A data directory "
            "may contain only the examples used by that study.",
            "",
            *table(data, root),
        ]
    )
    return "\n".join(lines)


def update_section(current, papers, root):
    if current.count(START) != 1 or current.count(END) != 1 or current.index(END) < current.index(START):
        raise ValueError("README requires one ordered pair of catalog markers")
    return (
        current.split(START)[0]
        + START
        + "\n\n"
        + render(papers, root)
        + "\n\n"
        + END
        + current.split(END)[1]
    )


if __name__ == "__main__":
    import sys
    from main import main

    raise SystemExit(main(sys.argv[1:] or ["--all"]))
