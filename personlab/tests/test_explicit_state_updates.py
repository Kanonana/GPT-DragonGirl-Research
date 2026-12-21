import unittest
from personlab.scripts.run_experiment import apply_explicit_state_updates
from personlab.persona_lab.context_state import ContextState


class SessionStub:
    def __init__(self):
        self.context = ContextState()


class ExplicitStateUpdateTests(unittest.TestCase):
    def test_explicit_constraint_is_stored(self):
        session = SessionStub()
        apply_explicit_state_updates(session, {"state_updates":[
            {"kind":"explicit_constraint","value":"Use Simplified Chinese"}
        ]})
        self.assertEqual(session.context.explicit_user_constraints,["Use Simplified Chinese"])

    def test_temporary_preference_is_stored(self):
        session = SessionStub()
        apply_explicit_state_updates(session, {"state_updates":[
            {"kind":"temporary_preference","value":"Be concise"}
        ]})
        self.assertEqual(session.context.temporary_preferences,["Be concise"])

    def test_unknown_update_kind_is_rejected(self):
        with self.assertRaises(ValueError):
            apply_explicit_state_updates(SessionStub(), {"state_updates":[
                {"kind":"infer_personality","value":"guess"}
            ]})

    def test_empty_value_is_rejected(self):
        with self.assertRaises(ValueError):
            apply_explicit_state_updates(SessionStub(), {"state_updates":[
                {"kind":"explicit_constraint","value":" "}
            ]})


if __name__ == "__main__":
    unittest.main()
