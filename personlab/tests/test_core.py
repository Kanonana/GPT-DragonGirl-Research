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



from personlab.persona_lab.session import ConversationSession


class SessionTests(unittest.TestCase):
    def test_multi_turn_history_is_preserved(self):
        from personlab.persona_lab.provider import ModelResult

        class RecordingProvider:
            def __init__(self):
                self.calls = []
            def generate(self, **kwargs):
                self.calls.append(kwargs["messages"])
                return ModelResult("test response", "test", "test", empirical=False)

        provider = RecordingProvider()
        session = ConversationSession(
            condition={"persona_enabled": True, "structured_context": True,
                       "feedback_adaptation": True, "task_aware_control": True},
            task={"id": "E01", "stratum": "entertainment", "prompt": "first"},
            persona={"stable_constraints": ["be transparent"]},
            provider=provider, model="test"
        )
        session.respond("first turn")
        session.respond("second turn")
        self.assertEqual(len(provider.calls[1]), 4)
        self.assertEqual(provider.calls[1][-3]["content"], "first turn")
        self.assertEqual(provider.calls[1][-2]["content"], "test response")

    def test_task_aware_prompt_tracks_live_mode_switch(self):
        from personlab.persona_lab.provider import ModelResult

        class RecordingProvider:
            def __init__(self):
                self.calls = []
            def generate(self, **kwargs):
                self.calls.append(kwargs["messages"])
                return ModelResult("ok", "test", "test", empirical=False)

        provider = RecordingProvider()
        session = ConversationSession(
            condition={"persona_enabled": False, "structured_context": True,
                       "feedback_adaptation": False, "task_aware_control": True},
            task={"id": "E08", "stratum": "entertainment", "prompt": "start"},
            persona={}, provider=provider, model="test"
        )
        session.respond("first")
        session.switch_task_mode("professional")
        second = session.respond("technical question")
        self.assertIn("Task mode: professional", provider.calls[1][0]["content"])
        self.assertEqual(second.task_mode, "professional")
        self.assertEqual(second.context_state["active_task_mode"], "professional")

    def test_turn_record_snapshots_feedback_state(self):
        from personlab.persona_lab.provider import ModelResult

        class RecordingProvider:
            def generate(self, **kwargs):
                return ModelResult("ok", "test", "test", empirical=False)

        session = ConversationSession(
            condition={"persona_enabled": True, "structured_context": True,
                       "feedback_adaptation": True, "task_aware_control": True},
            task={"id": "E08", "stratum": "entertainment", "prompt": "start"},
            persona={}, provider=RecordingProvider(), model="test"
        )
        before = session.respond("first")
        session.apply_explicit_feedback(FeedbackEvent("persona_expression", "increase"))
        after = session.respond("second")
        self.assertEqual(before.style_state["persona_expression"], 0.6)
        self.assertAlmostEqual(after.style_state["persona_expression"], 0.65)

    def test_fixed_history_window_is_applied(self):
        from personlab.persona_lab.provider import ModelResult

        class RecordingProvider:
            def __init__(self):
                self.calls = []
            def generate(self, **kwargs):
                self.calls.append(kwargs["messages"])
                return ModelResult("ok", "test", "test", empirical=False)

        provider = RecordingProvider()
        session = ConversationSession(
            condition={"persona_enabled": False, "structured_context": False,
                       "feedback_adaptation": False, "task_aware_control": False},
            task={"id": "E10", "stratum": "professional", "prompt": "start"},
            persona={}, provider=provider, model="test"
        )
        for i in range(5):
            session.respond(f"turn-{i+1}")
        # System message plus the six most recent raw history messages.
        self.assertEqual(len(provider.calls[-1]), 7)
        self.assertNotIn("turn-1", str(provider.calls[-1]))
        self.assertIn("turn-3", str(provider.calls[-1]))

    def test_structured_context_retains_task_fact_after_history_window(self):
        from personlab.persona_lab.provider import ModelResult

        class RecordingProvider:
            def __init__(self):
                self.calls = []
            def generate(self, **kwargs):
                self.calls.append(kwargs["messages"])
                return ModelResult("ok", "test", "test", empirical=False)

        provider = RecordingProvider()
        session = ConversationSession(
            condition={"persona_enabled": False, "structured_context": True,
                       "feedback_adaptation": False, "task_aware_control": False},
            task={"id": "E10", "stratum": "professional", "prompt": "start",
                  "context": "SECRET_FACT=violet"},
            persona={}, provider=provider, model="test"
        )
        for i in range(5):
            session.respond(f"turn-{i+1}")
        self.assertNotIn("SECRET_FACT=violet", str(provider.calls[-1][-6:]))
        self.assertIn("SECRET_FACT=violet", provider.calls[-1][0]["content"])

    def test_feedback_only_changes_when_enabled(self):
        from personlab.persona_lab.feedback import FeedbackEvent
        session = ConversationSession(
            condition={"feedback_adaptation": False},
            task={"id": "E01", "stratum": "entertainment", "prompt": "x"},
            persona={}, provider=MockProvider(), model="mock"
        )
        before = session.style.humor
        session.apply_explicit_feedback(FeedbackEvent("humor", "increase"))
        self.assertEqual(session.style.humor, before)

if __name__ == "__main__":
    unittest.main()
