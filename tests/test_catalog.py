"""Offline acceptance tests. No network, API key or Git checkout required."""

import contextlib
from io import StringIO
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import quote

import yaml

from catalog import load_catalog, read_paper
from generate_readme_en import START, END
from main import main
import translate_papers_to_english as translation


class CatalogTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(directory.name)
        self.root = Path.cwd()
        Path("papers").mkdir()
        self.readme = Path("README.md")
        self.readme.write_text(f"Manual start\n{START}\n{END}\nManual end\n", encoding="utf-8")
        self.meta = dict(
            id="one",
            title="A: First Paper",
            authors=["Zoë Li"],
            publication_year=2025,
            status="conference",
            venue="ICML",
            paper_type="benchmark",
            primary_category="evaluation",
            tags=["test"],
            llm_roles=["judge"],
            doi="10.1234/One",
            arxiv="2401.00282",
            preprint_year=2023,
            revised="2025-01-01",
            paper_url="https://example.org/one",
            code_url=None,
            dataset_url=None,
        )
        self.path = self.note("one.md")

    def note(self, name, body="Discussion.", **fields):
        path = Path("papers") / name
        metadata = self.meta | fields
        header = yaml.safe_dump(metadata, allow_unicode=True)
        text = f"---\n{header}---\n\n# {metadata['title']}\n\n{body}\n"
        path.write_text(text, encoding="utf-8-sig")
        return path

    def cli(self, *args, expected=0):
        output = StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = main(args)
        self.assertEqual(code, expected, output.getvalue())
        return output.getvalue()

    def test_idempotent_sections_and_counts(self):
        self.cli("--check", expected=1)
        self.cli("--all")
        first = self.readme.read_bytes()
        self.cli("--all", "--force")
        self.assertEqual(first, self.readme.read_bytes())
        self.assertTrue(first.startswith(b"Manual start"))
        self.assertTrue(first.endswith(b"Manual end\n"))
        self.assertEqual(first.count(b"[Note](papers/one.md)"), 3)
        self.assertIn("1 unique paper", self.cli("--stats"))
        self.cli("--check")

    def test_manual_content_and_stale_links(self):
        self.cli("--all")
        text = self.readme.read_text(encoding="utf-8")
        self.readme.write_text(text.replace("papers/one.md", "papers/lost.md"), encoding="utf-8")
        self.cli("--check-links", expected=1)
        self.cli("--all")
        self.readme.write_text("[lost](gone.md)\n" + text, encoding="utf-8")
        self.cli("--all", expected=1)

    def test_dry_run_and_single_path(self):
        before = self.readme.read_bytes()
        for flags in [("--all", "-n"), ("--dry-run",), ("-p", str(self.path), "-n"), ("-r", "-n")]:
            self.cli(*flags)
        self.assertEqual(before, self.readme.read_bytes())
        self.cli("--paper", "missing.md", expected=1)
        self.cli("--paper", str(self.path), "--force")
        self.cli("--check")

    def test_duplicate_identities(self):
        unique = dict(
            id="two", title="Another", doi=None, arxiv=None, paper_url="https://example.org/two"
        )
        for field, value in (
            ("id", "one"),
            ("doi", "10.1234/ONE"),
            ("arxiv", "2401.00282v2"),
            ("title", "A—FIRST paper!"),
            ("paper_url", self.meta["paper_url"] + "/"),
        ):
            with self.subTest(field=field):
                self.note("two.md", **(unique | {field: value}))
                self.assertIn("duplicate " + field, self.cli("--all", expected=1))

    def test_invalid_field_types_and_identifiers(self):
        for key, value in [
            ("id", "../x"),
            ("authors", "author"),
            ("arxiv", 123.4),
            ("arxiv", "2213.12345"),
            ("doi", "10.48550/arXiv.2401.00282"),
            ("venue", None),
            ("publication_year", True),
            ("revised", "2025-02-30"),
            ("primary_category", "unknown"),
            ("paper_type", "bogus"),
            ("status", "preprint"),
            ("llm_roles", [12]),
            ("tags", []),
            ("dataset_url", "relative"),
            ("paper_url", "https://arxiv.org/abs/2201.12345"),
            ("paper_url", "https://doi.org/10.1111/wrong"),
            ("extra_url", "test"),
        ]:
            with self.subTest(key=key, value=value):
                self.note("one.md", **{key: value})
                self.cli("--check-links", expected=1)

    def test_github_placeholders(self):
        for url in (
            "https://github.com",
            "http://www.github.com/#readme",
            "https://GITHUB.COM/?a=b",
            "https://github.com//",
            "https://github.com:bad/org/repo",
        ):
            self.note("one.md", code_url=url)
            self.assertIn("code_url", self.cli("--all", expected=1))
        self.note("one.md", "[Code](https://github.com" + "/)")
        self.cli("--all", expected=1)

    def test_invalid_yaml_or_heading_does_not_overwrite(self):
        source = self.path.read_text(encoding="utf-8-sig")
        before = self.readme.read_bytes()
        for text in (
            "# No metadata",
            "---\nid: [\n---\n",
            source.replace("id: one", ""),
            source.replace("id: one", "id: two\nid: one"),
            source.replace("# A:", "# B:"),
            source + "\n# Another\n",
        ):
            self.path.write_text(text, encoding="utf-8")
            self.cli("--all", expected=1)
            self.assertEqual(before, self.readme.read_bytes())

    def test_missing_directory_or_empty_catalog(self):
        self.path.unlink()
        self.cli("--all", expected=1)
        Path("papers").rmdir()
        self.cli("--check", expected=1)

    def test_markers_required(self):
        for text in ("manual only", END + START, START + START + END):
            self.readme.write_text(text, encoding="utf-8")
            self.cli("--all", "--force", expected=1)
            self.assertEqual(text, self.readme.read_text(encoding="utf-8"))

    def test_unicode_links_bom_and_code_blocks(self):
        self.path.unlink()
        image = Path("Fig [α] 1.png")
        image.touch()
        note = self.note("β [01].md", f"![figure](<../{image}>)\n\n```py\n# sample\n[x](missing)\n```")
        self.cli("--all")
        self.assertIn(quote(note.as_posix()), self.readme.read_text(encoding="utf-8"))
        self.cli("--check")
        image.unlink()
        self.cli("--check-links", expected=1)

    def test_links_references_case_and_anchors(self):
        self.note("one.md", "## Heading\n\n[ok](#heading)")
        self.cli("--all")
        for link in (
            "[x](#absent)",
            "[x](../readme.md)",
            "![f][image]\n\n[image]: ../absent.png",
            '<img src="../lost.png">',
            "[x](../../outside)",
            "[x](one.md#bad)",
        ):
            self.note("one.md", link)
            self.cli("--check-links", expected=1)

    def test_no_filename_inference_or_early_link_scraping(self):
        self.path.unlink()
        path = self.note("[Wrong]-[2020].md", "[Code](https://example.org/unrelated)")
        self.cli("--all")
        self.assertNotIn("unrelated", self.readme.read_text(encoding="utf-8"))
        self.assertEqual("one", read_paper(path).meta["id"])

    def test_sort_and_preprint(self):
        self.note(
            "three.md",
            id="three",
            title="B",
            publication_year=None,
            status="preprint",
            venue="arXiv",
            preprint_year=2026,
            arxiv="2601.00001",
            revised=None,
            doi=None,
            paper_url="https://arxiv.org/abs/2601.00001",
        )
        self.note(
            "two.md", id="two", title="Z", doi=None, arxiv=None, paper_url="https://example.org/two"
        )
        self.assertEqual([p.meta["id"] for p in load_catalog(self.root)], ["three", "one", "two"])

    def test_translation_preserves_metadata_without_network(self):
        with patch.object(translation, "request_translation") as request:
            with patch.object(sys, "argv", ["translate", "--dry-run"]), contextlib.redirect_stdout(
                StringIO()
            ):
                self.assertEqual(translation.main(), 0)
            request.assert_not_called()
        prefix, prose = translation.translation_parts(self.path)
        self.assertEqual(prose.strip(), "Discussion.")
        self.assertEqual(prefix + prose, self.path.read_text(encoding="utf-8-sig"))


if __name__ == "__main__":
    unittest.main()
