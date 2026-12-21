import unittest
from personlab.scripts.run_experiment import compose_task_input


class ExperimentStimulusTests(unittest.TestCase):
    def test_context_is_presented_to_all_conditions_on_first_turn(self):
        task={"context":"known fact: violet","prompt":"answer"}
        turn={"user":"What is the fact?"}
        text=compose_task_input(task,turn,0)
        self.assertIn("known fact: violet",text)
        self.assertIn("What is the fact?",text)

    def test_context_is_not_repeated_on_later_turns(self):
        task={"context":"known fact: violet"}
        turn={"user":"follow up"}
        self.assertEqual(compose_task_input(task,turn,1),"follow up")

    def test_tasks_without_context_are_unchanged(self):
        self.assertEqual(compose_task_input({},{"user":"hello"},0),"hello")


if __name__ == "__main__":
    unittest.main()
