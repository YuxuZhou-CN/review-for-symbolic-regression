import argparse
import re
import sys
from pathlib import Path
from typing import Optional

import generate_readme_en


PAPER_DIR = Path("papers")
README_PATH = Path("README.md")

FILENAME_PATTERN = re.compile(r"^\[([^\]]+)\]-\[([^\]]+)\]-\[(\d{4})\]-\[([^\]]+)\]\.md$")
TITLE_LINE_PATTERN = re.compile(r"^\[([^\]]+)\]\s*-\s*\[([^\]]+)\]\s*-\s*\[(\d{4})\]\s*-\s*\[([^\]]+)\]$")


def parse_title_line(content: str) -> Optional[dict]:
    for line in content.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            stripped = stripped.lstrip("#").strip()
        match = TITLE_LINE_PATTERN.match(stripped)
        if not match:
            return None
        direction, venue, year, title = match.groups()
        return {
            "direction": direction,
            "venue": venue,
            "year": year,
            "title": title,
        }
    return None


def parse_filename(filename: str) -> Optional[dict]:
    match = FILENAME_PATTERN.match(filename)
    if not match:
        return None
    direction, venue, year, title = match.groups()
    return {
        "direction": direction,
        "venue": venue,
        "year": year,
        "title": title,
    }


def sanitize_piece(value: str, *, preserve_spaces: bool = False) -> str:
    value = value.strip()
    value = re.sub(r'[\\/:*?"<>|\r\n]+', "-", value)
    if not preserve_spaces:
        value = re.sub(r"\s+", "-", value)
    value = re.sub(r"-{2,}", "-", value).strip("-")
    return value or "unknown"


def expected_filename(metadata: dict) -> str:
    direction = sanitize_piece(metadata["direction"], preserve_spaces=True)
    venue = sanitize_piece(metadata["venue"])
    year = sanitize_piece(metadata["year"])
    title = sanitize_piece(metadata["title"])
    return f"[{direction}]-[{venue}]-[{year}]-[{title}].md"


def parse_paper(path: Path) -> Optional[dict]:
    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise RuntimeError(f"Failed to read {path}: {exc}") from exc

    metadata = parse_filename(path.name) or parse_title_line(content)
    if metadata is None:
        return None
    metadata["filename"] = path.name
    return metadata


def rename_papers(*, dry_run: bool = False, force: bool = False) -> tuple[int, int, int]:
    if not PAPER_DIR.exists():
        print(f"Directory does not exist: {PAPER_DIR}")
        return 0, 0, 1

    renamed = 0
    skipped = 0
    errors = 0
    for path in sorted(PAPER_DIR.glob("*.md")):
        try:
            metadata = parse_paper(path)
            if metadata is None:
                print(f"Could not parse title, skipped: {path.name}")
                skipped += 1
                continue

            new_name = expected_filename(metadata)
            new_path = path.with_name(new_name)
            if path.name == new_name:
                if force:
                    print(f"Already standard: {path.name}")
                else:
                    print(f"Standard file name, skipped: {path.name}")
                skipped += 1
                continue

            if new_path.exists():
                print(f"Target already exists, skipped: {path.name} -> {new_name}")
                skipped += 1
                continue

            if dry_run:
                print(f"[DRY RUN] Rename: {path.name} -> {new_name}")
            else:
                path.rename(new_path)
                print(f"Renamed: {path.name} -> {new_name}")
            renamed += 1
        except Exception as exc:
            print(f"Failed to process {path.name}: {exc}")
            errors += 1

    print(f"\nSummary: renamed {renamed}, skipped {skipped}, errors {errors}")
    return renamed, skipped, errors


def check_papers() -> int:
    if not PAPER_DIR.exists():
        print(f"Directory does not exist: {PAPER_DIR}")
        return 1

    invalid = 0
    for path in sorted(PAPER_DIR.glob("*.md")):
        metadata = parse_paper(path)
        if metadata is None:
            print(f"[invalid] {path.name}")
            invalid += 1
    if invalid == 0:
        print("All paper notes can be parsed.")
    else:
        print(f"Invalid paper notes: {invalid}")
    return 1 if invalid else 0


def update_readme() -> int:
    return generate_readme_en.main()


def main() -> int:
    parser = argparse.ArgumentParser(description="Maintain the English paper index.")
    parser.add_argument("--paper", "-p", help="Parse one paper note and regenerate README.md.")
    parser.add_argument("--all", "-a", action="store_true", help="Regenerate README.md from all papers.")
    parser.add_argument("--force", "-f", action="store_true", help="Keep compatibility with the previous workflow.")
    parser.add_argument("--check", "-c", action="store_true", help="Check whether paper notes can be parsed.")
    parser.add_argument("--rename", "-r", action="store_true", help="Rename paper files according to their first heading.")
    parser.add_argument("--dry-run", "-n", action="store_true", help="Preview renames without changing files.")
    args = parser.parse_args()

    if args.rename:
        _, _, errors = rename_papers(dry_run=args.dry_run, force=args.force)
        return 1 if errors else 0

    if args.check:
        return check_papers()

    if args.paper:
        paper_path = Path(args.paper)
        if not paper_path.exists():
            print(f"File does not exist: {paper_path}")
            return 1
        metadata = parse_paper(paper_path)
        if metadata is None:
            print(f"Could not parse paper note: {paper_path}")
            return 1
        print(f"Parsed: {metadata['title']}")
        return update_readme()

    if args.all:
        return update_readme()

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
