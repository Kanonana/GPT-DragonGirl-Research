import json
import tempfile
import unittest
from pathlib import Path
from personlab.scripts.analyze_paired_ratings import analyze, holm_adjust, sign_flip_pvalue


class PairedAnalysisTests(unittest.TestCase):
    def test_holm_adjustment_is_monotone_in_sorted_order(self):
        adjusted = holm_adjust([0.03, 0.01, 0.2])
        self.assertAlmostEqual(adjusted[1], 0.03)
        self.assertAlmostEqual(adjusted[0], 0.06)
        self.assertAlmostEqual(adjusted[2], 0.2)

    def test_sign_flip_exact(self):
        self.assertEqual(sign_flip_pvalue([1.0, 1.0]), 0.5)

    def test_pairs_conditions_within_run_and_task(self):
        conditions = ["G1", "G2", "G3", "G5", "G4"]
        mapping, ratings = [], []
        for task_i in (1, 2):
            for cond_i, cond in enumerate(conditions):
                blind = f"BL-{task_i}-{cond}"
                mapping.append({
                    "blind_id":blind,"record_id":f"r{task_i}:{cond}:T{task_i}",
                    "run_id":f"run-{task_i}","condition_id":cond,
                    "task_id":f"T{task_i}"
                })
                score = cond_i + 1
                for rater in ("R1", "R2"):
                    ratings.append({
                        "blind_id":blind,"rater_id":rater,
                        "construct":"persona_adherence","score":score
                    })
        with tempfile.TemporaryDirectory() as td:
            rp=Path(td)/"ratings.jsonl"
            kp=Path(td)/"key.json"
            rp.write_text("\n".join(json.dumps(x) for x in ratings)+"\n",encoding="utf-8")
            kp.write_text(json.dumps({"mapping":mapping}),encoding="utf-8")
            result=analyze(str(rp),str(kp))
        g2g1=next(x for x in result["contrasts"] if x["contrast"]=="persona_added")
        self.assertEqual(g2g1["n_paired_run_task_units"],2)
        self.assertAlmostEqual(g2g1["mean_paired_difference"],1.0)

    def test_requires_run_id_for_pairing(self):
        with tempfile.TemporaryDirectory() as td:
            rp=Path(td)/"ratings.jsonl"
            kp=Path(td)/"key.json"
            rp.write_text(json.dumps({"blind_id":"BL-1","rater_id":"R1","construct":"x","score":3})+"\n",encoding="utf-8")
            kp.write_text(json.dumps({"mapping":[{"blind_id":"BL-1","condition_id":"G1","task_id":"T1"}]}),encoding="utf-8")
            with self.assertRaises(ValueError):
                analyze(str(rp),str(kp))


if __name__ == "__main__":
    unittest.main()
