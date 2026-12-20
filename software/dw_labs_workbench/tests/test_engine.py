import tempfile, unittest
from pathlib import Path
from engine import default_library, add_entry, search_entries, record_model_run, save_library, load_library

class WorkbenchTests(unittest.TestCase):
    def test_separate_models(self):
        d=default_library()
        self.assertNotEqual(d["god_code_model"]["model_id"],d["confidence_model"]["model_id"])
        self.assertTrue(d["god_code_model"]["independent_of_confidence_scale"])
    def test_library_roundtrip_and_hash(self):
        d=default_library(); e=add_entry(d,"test","OBSERVATION","sample")
        self.assertEqual(len(e["sha256"]),64)
        self.assertEqual(search_entries(d,"sample")[0]["id"],e["id"])
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"library.json"; save_library(p,d); self.assertEqual(load_library(p)["entries"][0]["title"],"test")
    def test_historical_reports_and_research_spine(self):
        d=default_library()
        self.assertEqual([r["track"] for r in d["model_runs"]],["MUSE_MOOSE","CHATGPT"])
        self.assertEqual(len(d["hart_integrated_research_spine"]["stages"]),6)
    def test_model_tracks_separate(self):
        d=default_library()
        a=record_model_run(d,"CHATGPT","run A","input A","output A")
        b=record_model_run(d,"MUSE_MOOSE","run B","input B","output B")
        self.assertNotEqual(a["run_id"],b["run_id"])
        self.assertEqual([r["track"] for r in d["model_runs"][-2:]],["CHATGPT","MUSE_MOOSE"])

if __name__=="__main__": unittest.main()
