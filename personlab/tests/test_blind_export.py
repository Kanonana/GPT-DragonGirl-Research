import json
import tempfile
import unittest
from pathlib import Path
from personlab.scripts.blind_export import export_blinded


class BlindExportTests(unittest.TestCase):
    def test_blind_export_removes_condition_and_model_fields(self):
        record = {
            "evidence_stream":"EXP","empirical":True,"record_id":"run:G1:E01",
            "condition_id":"G1","task_id":"E01","constructs":["persona_adherence"],
            "model_provider":"provider-secret","model_version":"model-secret",
            "turns":[{"user_text":"hello","response_text":"hi"}]
        }
        with tempfile.TemporaryDirectory() as td:
            source=Path(td)/"in.jsonl"
            output=Path(td)/"blind.jsonl"
            key=Path(td)/"key.json"
            source.write_text(json.dumps(record)+"\n",encoding="utf-8")
            result=export_blinded(str(source),str(output),str(key),seed=17)
            blind=json.loads(output.read_text(encoding="utf-8").splitlines()[0])
            mapping=json.loads(key.read_text(encoding="utf-8"))
        self.assertEqual(result["records"],1)
        self.assertNotIn("condition_id",blind)
        self.assertNotIn("model_version",blind)
        self.assertEqual(mapping["mapping"][0]["condition_id"],"G1")

    def test_rejects_dry_run_records(self):
        record={"evidence_stream":"SOFTWARE_DRY_RUN","empirical":False,"record_id":"dry",
                "turns":[{"user_text":"x","response_text":"y"}]}
        with tempfile.TemporaryDirectory() as td:
            source=Path(td)/"in.jsonl"
            source.write_text(json.dumps(record)+"\n",encoding="utf-8")
            with self.assertRaises(ValueError):
                export_blinded(str(source),str(Path(td)/"blind.jsonl"),str(Path(td)/"key.json"))


if __name__ == "__main__":
    unittest.main()
