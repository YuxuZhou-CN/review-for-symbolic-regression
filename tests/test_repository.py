"""Cross-check the live collection independently of the README renderer."""

from collections import Counter
from pathlib import Path
import re
import unittest
from urllib.parse import unquote

from catalog import CATEGORIES, load_catalog, check_links, display_year


ROOT = Path(__file__).resolve().parents[1]


class RepositoryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.papers = load_catalog(ROOT)
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8-sig")

    def test_index_coverage_and_statistics(self):
        primary = self.readme.split("## Paper Index by Research Topic\n")[1].split(
            "## LLM for Symbolic Regression\n"
        )[0]
        paths = [unquote(path) for path in re.findall(r"\[Note\]\(([^)]+)\)", primary)]
        expected = [p.path.relative_to(ROOT).as_posix() for p in self.papers]
        self.assertCountEqual(paths, expected)
        self.assertEqual(len(paths), len(set(paths)))
        self.assertIn(f"**{len(paths)} unique papers**", self.readme)
        for key, heading in CATEGORIES.items():
            section = primary.split("### " + heading + "\n")[1].split("### ")[0]
            years = [int(y) for y in re.findall(r"^\| (\d{4}) \|", section, re.M)]
            expected_years = [
                display_year(p.meta) for p in self.papers if p.meta["primary_category"] == key
            ]
            self.assertEqual(years, sorted(expected_years, reverse=True))

    def test_known_merges_and_resource_types(self):
        counts = Counter(p.meta["arxiv"] for p in self.papers)
        for key in ("2506.04282", "2404.18400", "2412.18890", "2409.09359", "2504.10415"):
            self.assertEqual(counts[key], 1)
        notes = {p.meta["id"]: p.meta for p in self.papers}
        self.assertFalse(notes["rag-sr"]["llm_roles"])
        self.assertEqual(notes["scaling-laws"]["status"], "workshop")
        self.assertNotEqual(notes["snip"]["code_url"], notes["snip"]["pretraining_url"])
        self.assertNotEqual(notes["pysr"]["code_url"], notes["pysr"]["source_url"])
        self.assertIn("huggingface.co/datasets/", notes["llm-srbench"]["dataset_url"])
        self.assertNotEqual(notes["llm-srbench"]["dataset_url"], notes["llm-srbench"]["code_url"])

    def test_local_destinations_and_figure_coverage(self):
        check_links(ROOT, self.papers, self.readme)
        figures = {
            unquote(link)
            for p in self.papers
            for link in re.findall(r"\]\(\.\./images/([^)]+)\)", p.body)
        }
        self.assertTrue({p.name for p in (ROOT / "images").glob("*.png")} <= figures)
