import json
import tempfile
import unittest
from pathlib import Path
from personlab.scripts.aggregate_ratings import aggregate, quadratic_weighted_kappa


class RatingAggregationTests(unittest.TestCase):
    def test_perfect_agreement_kappa(self):
        self.assertEqual(quadratic_weighted_kappa([1, 2, 4, 5], [1, 2, 4, 5]), 1.0)

    def test_aggregate_two_raters(self):
        rows = [
            {"record_id":"r1","rater_id":"A","condition_id":"G1","task_id":"E01","construct":"persona_adherence","score":4},
            {"record_id":"r1","rater_id":"B","condition_id":"G1","task_id":"E01","construct":"persona_adherence","score":4},
            {"record_id":"r2","rater_id":"A","condition_id":"G1","task_id":"E01","construct":"persona_adherence","score":3},
            {"record_id":"r2","rater_id":"B","condition_id":"G1","task_id":"E01","construct":"persona_adherence","score":4},
        ]
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ratings.jsonl"
            p.write_text("\n".join(json.dumps(x) for x in rows) + "\n", encoding="utf-8")
            result = aggregate(str(p))
        item = result["summary"][0]
        self.assertEqual(item["n_ratings"], 4)
        self.assertEqual(item["two_rater_complete_pairs"], 2)
        self.assertEqual(item["rater_pair_count"], 1)
        self.assertIsNotNone(result["inter_rater_agreement_by_rater_pair"][0]["quadratic_weighted_kappa"])

    def test_rejects_duplicate_rater_record_construct(self):
        rows = [
            {"record_id":"r1","rater_id":"A","condition_id":"G1","task_id":"E01","construct":"naturalness","score":3},
            {"record_id":"r1","rater_id":"A","condition_id":"G1","task_id":"E01","construct":"naturalness","score":4},
        ]
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ratings.jsonl"
            p.write_text("\n".join(json.dumps(x) for x in rows), encoding="utf-8")
            with self.assertRaises(ValueError):
                aggregate(str(p))


if __name__ == "__main__":
    unittest.main()
