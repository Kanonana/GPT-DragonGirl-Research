import json
import unittest
from unittest.mock import patch
from personlab.persona_lab.openai_compatible import OpenAICompatibleProvider


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload
        self.headers = {"x-request-id": "req-test"}
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def read(self):
        return json.dumps(self.payload).encode("utf-8")


class OpenAICompatibleProviderTests(unittest.TestCase):
    @patch("personlab.persona_lab.openai_compatible.urllib.request.urlopen")
    def test_parses_chat_completion_and_usage(self, mocked):
        mocked.return_value = FakeResponse({
            "id": "chatcmpl-test",
            "model": "test-model-v1",
            "choices": [{"message": {"content": "hello"}}],
            "usage": {"prompt_tokens": 12, "completion_tokens": 3}
        })
        provider = OpenAICompatibleProvider(
            base_url="https://example.invalid/v1",
            api_key="test-secret",
            max_retries=0
        )
        result = provider.generate(
            messages=[{"role": "user", "content": "hi"}],
            model="test-model-v1", temperature=0, max_output_tokens=10
        )
        self.assertEqual(result.text, "hello")
        self.assertEqual(result.input_tokens, 12)
        self.assertEqual(result.output_tokens, 3)
        self.assertTrue(result.empirical)
        self.assertEqual(result.request_id, "chatcmpl-test")

    def test_requires_credentials(self):
        with self.assertRaises(ValueError):
            OpenAICompatibleProvider(base_url="https://example.invalid/v1", api_key="")


if __name__ == "__main__":
    unittest.main()
