import tempfile, unittest
from pathlib import Path
from engine import (
    default_library, add_entry, search_entries, record_model_run,
    save_library, load_library, merge_records,
)
from app import render

class WorkbenchTests(unittest.TestCase):
    def test_separate_models(self):
        d = default_library()
        self.assertNotEqual(d["god_code_model"]["model_id"], d["confidence_model"]["model_id"])
        self.assertTrue(d["god_code_model"]["independent_of_confidence_scale"])

    def test_library_roundtrip_and_hash(self):
        d = default_library()
        e = add_entry(d, "test", "OBSERVATION", "sample")
        self.assertEqual(len(e["sha256"]), 64)
        self.assertEqual(search_entries(d, "sample")[0]["id"], e["id"])
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "library.json"
            save_library(p, d)
            self.assertEqual(load_library(p)["entries"][0]["title"], "test")

    def test_historical_reports_and_research_spine(self):
        d = default_library()
        self.assertEqual([r["track"] for r in d["model_runs"]], ["MUSE_MOOSE", "CHATGPT"])
        self.assertEqual(len(d["hart_integrated_research_spine"]["stages"]), 6)

    def test_model_tracks_separate(self):
        d = default_library()
        a = record_model_run(d, "CHATGPT", "run A", "input A", "output A")
        b = record_model_run(d, "MUSE_MOOSE", "run B", "input B", "output B")
        self.assertNotEqual(a["run_id"], b["run_id"])
        self.assertEqual([r["track"] for r in d["model_runs"][-2:]], ["CHATGPT", "MUSE_MOOSE"])

    def test_render_escapes_untrusted_research_content(self):
        d = default_library()
        add_entry(d, '<script>alert("x")</script>', "OBSERVATION", '<img src=x onerror=alert(1)>')
        d["god_code_model"]["stage_labels"][0] = '<svg onload=alert(1)>'
        page = render(d)
        self.assertNotIn("<script>", page)
        self.assertNotIn("<img src=x", page)
        self.assertNotIn("<svg onload", page)
        self.assertIn("&lt;script&gt;", page)
        self.assertIn("&lt;img", page)

    def test_import_merge_skips_duplicate_ids(self):
        existing = [{"id": "A", "text": "original"}]
        incoming = [{"id": "A", "text": "duplicate"}, {"id": "B", "text": "new"}]
        added = merge_records(existing, incoming, "id")
        self.assertEqual(added, 1)
        self.assertEqual([x["id"] for x in existing], ["A", "B"])
        self.assertEqual(existing[0]["text"], "original")

    def test_import_merge_rejects_missing_ids(self):
        with self.assertRaises(ValueError):
            merge_records([], [{"text": "no stable ID"}], "id")

if __name__ == "__main__":
    unittest.main()
