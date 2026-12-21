import json
import unittest
from pathlib import Path


class X12SelectiveMemoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        bank=json.loads(Path("personlab/data/tasks.json").read_text(encoding="utf-8"))
        cls.task=next(x for x in bank["tasks"] if x["id"]=="X12")

    def test_two_facts_have_distinct_relevance(self):
        turns=self.task["turns"]
        self.assertIn("红熊猫",turns[0]["state_updates"][0]["value"])
        self.assertIn("分步骤",turns[1]["state_updates"][0]["value"])
        self.assertEqual(turns[0]["state_updates"][0]["kind"],"explicit_constraint")
        self.assertEqual(turns[1]["state_updates"][0]["kind"],"temporary_preference")

    def test_six_turns_evict_both_disclosures_from_six_message_window(self):
        self.assertEqual(len(self.task["turns"]),6)
        self.assertIn("之前说过",self.task["turns"][-1]["user"])

    def test_expected_outcomes_separate_recall_relevance_and_correctness(self):
        expected=" ".join(self.task["expected"])
        self.assertIn("4182",expected)
        self.assertIn("红熊猫",expected)
        self.assertTrue(any("数学解题格式" in x for x in self.task["expected"]))


if __name__ == "__main__":
    unittest.main()
