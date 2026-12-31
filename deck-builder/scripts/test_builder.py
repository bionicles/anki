import json
import tempfile
import unittest
from pathlib import Path

from build_deck import build, rendered
from build_exam import check_media, check_outline, figure_table
from audit_releases import audit


class BuilderTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_render_matches_anki_unicode(self):
        self.assertEqual(rendered("x\u0307 < 2"), "ẋ &lt; 2")

    def test_hidden_duplicates_leave_destination_intact(self):
        src, out = self.root / "input.json", self.root / "output.tsv"
        out.write_text("old")
        for other in ({"type": "reversed", "back": "CAFÉ"},
                      {"type": "varied", "back": "drink", "variants": ["café"]}):
            notes = [dict(id="a", type="basic", front="cafe\u0301", back="coffee"),
                     dict(id="b", front="coffee", **other)]
            src.write_text(json.dumps(dict(deck="demo", namespace="test", notes=notes)))
            with self.assertRaisesRegex(ValueError, "review cue"):
                build(src, out)
            self.assertEqual(out.read_text(), "old")

    def test_inventory_counts_distinct_ids_in_each_domain(self):
        path = self.root / "plan.csv"
        path.write_text("domain,objective,minimum_cards\nA,X,2\nB,X,0\n")
        row = dict(domain="A", objective="X", card_ids="a")
        with self.assertRaisesRegex(ValueError, "missing"):
            check_outline(path, [row])
        rows = [row, row, dict(domain="B", objective="X", card_ids="")]
        with self.assertRaisesRegex(ValueError, "distinct"):
            check_outline(path, rows)
        check_outline(path, rows + [dict(row, card_ids="b")])

    def test_visual_claim_requires_matching_side(self):
        for tag, side in (("visual::question", 0), ("visual::worked", 1)):
            cards = [{"CardID": "sample", "Tags": "type::case " + tag}]
            sides = [{}, {}]
            with self.assertRaisesRegex(ValueError, "missing image"):
                check_media(cards, *sides)
            sides[side]["sample"] = "plot"
            check_media(cards, *sides)
            with self.assertRaisesRegex(ValueError, "missing image"):
                check_media(cards, *reversed(sides))

    def test_media_manifest(self):
        path = self.root / "figures.tsv"
        header = "CardID\tSide\tFilename\tDescription\n"
        row = "a\tfront\tplot.png\tTrace\n"
        path.write_text(header + row)
        with self.assertRaises(ValueError):
            figure_table(path)
        (self.root / "plot.png").write_bytes(b"sample")
        self.assertIn("a", figure_table(path)[0])
        path.write_text(header + row * 2)
        with self.assertRaises(ValueError):
            figure_table(path)
        path.write_text(header + row.replace("plot.png", "../outside.png"))
        with self.assertRaises(ValueError):
            figure_table(path)

    def test_legacy_coverage(self):
        pkg = self.root / "demo.apkg"
        pkg.with_suffix(".tsv").write_text(
            "#columns:GUID\tCardID\tQuestion\tAnswer\tSource\tTags\n"
            "g\ta\tQ\tA\tS\tt\n")
        path = self.root / "coverage.csv"
        path.write_text("card_id\na\n")
        self.assertEqual(audit(pkg), {"g"})
        path.write_text("card_id\nb\n")
        with self.assertRaisesRegex(ValueError, "missing or unknown"):
            audit(pkg)
