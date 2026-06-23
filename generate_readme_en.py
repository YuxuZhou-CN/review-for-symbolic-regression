import re
from pathlib import Path
from urllib.parse import quote


PAPER_DIR = Path("papers")
README_PATH = Path("README.md")

TITLE_PATTERN = re.compile(r"^\[([^\]]+)\]\s*-\s*\[([^\]]+)\]\s*-\s*\[([^\]]+)\]\s*-\s*\[(.+)\]$")
FILENAME_PATTERN = re.compile(r"^\[([^\]]+)\]-\[([^\]]+)\]-\[([^\]]+)\]-\[(.+)\]\.md$")

SECTION_ORDER = [
    "Traditional SR",
    "LLM Priors",
    "LLM Search",
    "LLM Tool Use",
    "LLM SR Benchmarks",
    "LLM SR Applications",
    "LLM Search and Priors",
]


def slugify_heading(text: str) -> str:
    return re.sub(r"[^a-z0-9 -]", "", text.lower()).replace(" ", "-")


def markdown_link_path(path: Path) -> str:
    return quote(path.as_posix(), safe="/-._")


def extract_first_heading(content: str) -> str | None:
    for line in content.splitlines():
        stripped = line.strip()
        if stripped:
            return stripped.lstrip("#").strip() if stripped.startswith("#") else stripped
    return None


def parse_metadata(path: Path) -> dict | None:
    content = path.read_text(encoding="utf-8")

    match = FILENAME_PATTERN.match(path.name)
    if not match:
        heading = extract_first_heading(content)
        match = TITLE_PATTERN.match(heading or "")
    if not match:
        return None

    direction, venue, year, title = match.groups()
    return {
        "direction": direction,
        "venue": venue,
        "year": year,
        "title": title.replace(" ", "-"),
        "paper_url": extract_labeled_link(content, "paper"),
        "code_url": extract_labeled_link(content, "code"),
        "filename": path.name,
    }


def extract_labeled_link(content: str, label_keyword: str) -> str | None:
    for line in content.splitlines()[:20]:
        if label_keyword.lower() not in line.lower():
            continue
        match = re.search(r"\]\(([^)]+)\)", line)
        if match:
            return match.group(1)
    return None


def build_table_row(item: dict) -> str:
    paper_link = f"[Paper]({item['paper_url']})" if item.get("paper_url") else "-"
    code_link = f"[Code]({item['code_url']})" if item.get("code_url") else "-"
    note_path = markdown_link_path(PAPER_DIR / item["filename"])
    note_link = f"[Note]({note_path})"
    return f"| {item['year']} | {item['venue']} | {item['title']} | {paper_link} | {note_link} | {code_link} |"


def build_readme(items: list[dict]) -> str:
    sections = {name: [] for name in SECTION_ORDER}
    for item in items:
        sections.setdefault(item["direction"], []).append(item)

    lines = [
        '<div align="center">',
        "",
        "# LLM for Symbolic Regression",
        "",
        "[![Awesome](https://img.shields.io/badge/Awesome-0066CC?style=for-the-badge&logo=awesome-lists&logoColor=white)](https://github.com/sindresorhus/awesome)",
        "[![License](https://img.shields.io/badge/License-Apache%202.0-red?style=for-the-badge&logo=apache&logoColor=white)](http://www.apache.org/licenses/LICENSE-2.0)",
        "",
        "</div>",
        "",
        "## Table of Contents",
        "",
    ]

    active_sections = [name for name in SECTION_ORDER if sections.get(name)]
    active_sections.extend(sorted(name for name in sections if name not in SECTION_ORDER and sections[name]))
    for section in active_sections:
        lines.append(f"- [{section}](#{slugify_heading(section)})")

    lines.extend(["", "---", ""])

    for section in active_sections:
        lines.extend(
            [
                f"## {section}",
                "",
                "| Year | Venue / Journal | Paper | Link | Note | Code |",
                "| --- | --- | --- | --- | --- | --- |",
            ]
        )
        section_items = sorted(
            sections[section],
            key=lambda item: (item["year"], item["venue"], item["title"]),
            reverse=True,
        )
        lines.extend(build_table_row(item) for item in section_items)
        lines.extend(["| - | - | - | - | - | - |", "", "---", ""])

    lines.extend(
        [
            "## Repository Structure",
            "",
            "```text",
            "review-for-symbolic-regression/",
            "|-- images/             # Figures used by paper notes",
            "|-- papers/             # English paper notes",
            "|-- Example.md          # Paper note template",
            "|-- README.md           # English index",
            "```",
            "",
        ]
    )
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    if not PAPER_DIR.exists():
        raise SystemExit(f"Directory not found: {PAPER_DIR}")

    items = []
    skipped = []
    for path in sorted(PAPER_DIR.glob("*.md")):
        metadata = parse_metadata(path)
        if metadata is None:
            skipped.append(path.name)
            continue
        items.append(metadata)

    README_PATH.write_text(build_readme(items), encoding="utf-8")
    print(f"Generated {README_PATH} with {len(items)} papers.")
    if skipped:
        print("Skipped files:")
        for name in skipped:
            print(f"  - {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
