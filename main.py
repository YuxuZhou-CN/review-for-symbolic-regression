"""Maintain the symbolic regression bibliography from the repository root."""

import argparse
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

from catalog import check_links, load_catalog
from generate_readme_en import statistics, update_section


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--all", "-a", action="store_true", help="Regenerate the marked README section.")
    action.add_argument("--paper", "-p", type=Path, help="Check this note and rebuild the full index.")
    action.add_argument(
        "--check", "-c", action="store_true", help="Check notes, links and README freshness."
    )
    action.add_argument(
        "--check-links", action="store_true", help="Check local links and URL syntax offline."
    )
    action.add_argument("--stats", action="store_true", help="Count unique papers.")
    action.add_argument(
        "--rename", "-r", action="store_true", help="Audit stable names; never rename by category."
    )
    parser.add_argument(
        "--dry-run", "-n", action="store_true", help="Preview generation without writing."
    )
    parser.add_argument(
        "--force", "-f", action="store_true", help="Compatibility flag; never bypass validation."
    )
    args = parser.parse_args(argv)
    if not any(vars(args).values()):
        parser.print_help()
        return 0
    root = Path.cwd()
    try:
        papers = load_catalog(root)
        if args.stats:
            print("\n".join(statistics(papers)))
            return 0
        if args.paper and args.paper.resolve() not in {p.path.resolve() for p in papers}:
            raise ValueError(f"not a catalog note: {args.paper}")
        if args.rename:
            for paper in papers:
                if paper.path.stem != paper.meta["id"]:
                    print(f"Noncanonical name: {paper.path.name} (id: {paper.meta['id']})")
            print("Names are stable; no files renamed.")
            return 0
        path = root / "README.md"
        current = path.read_text(encoding="utf-8")
        if args.check_links:
            check_links(root, papers, current)
            print(f"Offline links OK: {len(papers)} papers.")
            return 0
        updated = update_section(current, papers, root)
        check_links(root, papers, current if args.check else updated)
        if current == updated:
            print(f"Up to date: {len(papers)} papers.")
        elif args.check:
            raise ValueError("README is stale; run python main.py --all")
        elif args.dry_run:
            print(f"Would update README.md: {len(papers)} papers.")
        elif args.all or args.paper:
            with NamedTemporaryFile(
                "w", encoding="utf-8", newline="\n", dir=root, delete=False, suffix=".tmp"
            ) as output:
                output.write(updated)
            Path(output.name).replace(path)
            print(f"Updated README.md: {len(papers)} papers.")
        else:
            parser.print_help()
    except (ValueError, OSError) as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
