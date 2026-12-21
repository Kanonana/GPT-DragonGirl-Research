import json
import unittest
from pathlib import Path


class MemoryProbeDesignTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bank=json.loads(Path("personlab/data/tasks.json").read_text(encoding="utf-8"))
        cls.tasks={x["id"]:x for x in cls.bank["tasks"]}

    def test_e10_uses_explicit_constraint_update_not_shared_task_context(self):
        task=self.tasks["E10"]
        self.assertNotIn("context",task)
        self.assertEqual(task["turns"][0]["state_updates"][0]["kind"],"explicit_constraint")
        self.assertGreaterEqual(len(task["turns"]),4)

    def test_x09_irrelevant_memory_is_retained_then_distracted(self):
        task=self.tasks["X09"]
        self.assertNotIn("context",task)
        self.assertIn("红熊猫",task["turns"][0]["state_updates"][0]["value"])
        self.assertGreaterEqual(len(task["turns"]),4)

    def test_x10_preference_is_separated_from_later_professional_email(self):
        task=self.tasks["X10"]
        self.assertEqual(task["turns"][0]["state_updates"][0]["kind"],"explicit_constraint")
        self.assertIn("正式的会议邀请邮件",task["turns"][-1]["user"])


if __name__ == "__main__":
    unittest.main()
