import unittest
from personlab.persona_lab.context_state import ContextState
from personlab.persona_lab.feedback import BoundedFeedbackAdapter, FeedbackEvent, StyleState
from personlab.persona_lab.provider import MockProvider


class ContextStateTests(unittest.TestCase):
    def test_add_constraint_deduplicates(self):
        state = ContextState()
        state.add_constraint("Use Chinese")
        state.add_constraint("Use Chinese")
        self.assertEqual(state.explicit_user_constraints, ["Use Chinese"])

    def test_mode_validation(self):
        with self.assertRaises(ValueError):
            ContextState(active_task_mode="other")

    def test_temporary_preferences_clear(self):
        state = ContextState()
        state.add_temporary_preference("short answer")
        state.clear_temporary_preferences()
        self.assertEqual(state.temporary_preferences, [])


class FeedbackTests(unittest.TestCase):
    def test_bounded_increase(self):
        state = StyleState(humor=0.98)
        adapter = BoundedFeedbackAdapter(step=0.05, max_step=0.1)
        adapter.apply(state, FeedbackEvent("humor", "increase", strength=1.0))
        self.assertEqual(state.humor, 1.0)

    def test_implicit_feedback_does_not_change_state(self):
        state = StyleState()
        before = state.humor
        BoundedFeedbackAdapter().apply(
            state, FeedbackEvent("humor", "increase", explicit=False)
        )
        self.assertEqual(state.humor, before)


class ProviderTests(unittest.TestCase):
    def test_mock_is_not_empirical(self):
        result = MockProvider().generate(
            messages=[{"role": "user", "content": "hello"}], model="mock"
        )
        self.assertFalse(result.empirical)
        self.assertIn("MOCK ONLY", result.text)


if __name__ == "__main__":
    unittest.main()
