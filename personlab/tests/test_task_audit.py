import unittest
from personlab.scripts.audit_tasks import audit


class TaskAuditTests(unittest.TestCase):
    def test_valid_multi_turn_task_bank(self):
        bank = {"tasks": [{
            "id":"E01","stratum":"entertainment","skill":"x","prompt":"p",
            "expected":["e"],"scores":["s"],
            "turns":[{"user":"hello","task_mode":"entertainment",
                      "feedback":{"dimension":"humor","direction":"increase","strength":0.5}}]
        }]}
        result = audit(bank)
        self.assertTrue(result["valid"])
        self.assertEqual(result["multi_turn_tasks"], 1)

    def test_duplicate_ids_are_rejected(self):
        task = {"id":"E01","stratum":"entertainment","skill":"x","prompt":"p","expected":["e"],"scores":["s"]}
        result = audit({"tasks":[task, task]})
        self.assertFalse(result["valid"])
        self.assertTrue(any("duplicate task id" in e for e in result["errors"]))

    def test_invalid_feedback_strength_is_rejected(self):
        bank = {"tasks":[{
            "id":"E01","stratum":"entertainment","skill":"x","prompt":"p",
            "expected":["e"],"scores":["s"],
            "turns":[{"user":"hello","task_mode":"entertainment",
                      "feedback":{"dimension":"humor","direction":"increase","strength":2}}]
        }]}
        self.assertFalse(audit(bank)["valid"])


if __name__ == "__main__":
    unittest.main()
