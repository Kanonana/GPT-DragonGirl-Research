import json
import tempfile
import unittest
from pathlib import Path
from personlab.scripts.personaeval_adapter import normalize, convert
from personlab.scripts.score_personaeval import score


class PersonaEvalAdapterTests(unittest.TestCase):
    def sample(self):
        return {
            "prompt": "Identify the speaker.",
            "gt": "Alice",
            "option1": "Alice", "option1_profile": "profile A",
            "option2": "Bob", "option2_profile": "profile B",
            "option3": "Carol", "option3_profile": "profile C",
            "option4": "Dave", "option4_profile": "profile D",
        }

    def test_normalize_preserves_gold_and_four_options(self):
        row = normalize(self.sample(), "Drama", 1)
        self.assertEqual(row["gold_label"], "Alice")
        self.assertEqual(len(row["options"]), 4)
        self.assertEqual(row["evidence_stream"], "BENCH")

    def test_rejects_missing_option(self):
        row = self.sample()
        del row["option4"]
        with self.assertRaises(ValueError):
            normalize(row, "Drama", 1)

    def test_convert_and_score(self):
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "in.csv"
            gold = Path(td) / "gold.jsonl"
            pred = Path(td) / "pred.jsonl"
            source.write_text(
                "prompt,gt,option1,option1_profile,option2,option2_profile,option3,option3_profile,option4,option4_profile\n"
                '"Who?",Alice,Alice,A,Bob,B,Carol,C,Dave,D\n',
                encoding="utf-8"
            )
            self.assertEqual(convert(str(source), str(gold), "Drama"), 1)
            item = json.loads(gold.read_text(encoding="utf-8").splitlines()[0])
            pred.write_text(json.dumps({"record_id": item["record_id"], "prediction": "Alice"}) + "\n", encoding="utf-8")
            result = score(str(gold), str(pred))
            self.assertEqual(result["accuracy_on_matched"], 1.0)
            self.assertEqual(result["construct"], "role_identification")


if __name__ == "__main__":
    unittest.main()
