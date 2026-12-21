"""Opt-in OpenAI-compatible chat-completions provider.

No network request occurs at import time. Credentials are read from environment
variables and never serialized into experiment records.
"""
from __future__ import annotations
import json
import os
import time
import urllib.error
import urllib.request
from .provider import ModelResult


class ProviderError(RuntimeError):
    pass


class OpenAICompatibleProvider:
    def __init__(self, *, base_url: str | None = None, api_key: str | None = None,
                 timeout_seconds: int = 60, max_retries: int = 2,
                 retry_backoff_seconds: float = 1.0):
        self.base_url = (base_url or os.getenv("PERSONALAB_BASE_URL", "")).rstrip("/")
        self.api_key = api_key or os.getenv("PERSONALAB_API_KEY", "")
        self.timeout_seconds = timeout_seconds
        self.max_retries = max(0, int(max_retries))
        self.retry_backoff_seconds = max(0.0, float(retry_backoff_seconds))
        if not self.base_url:
            raise ValueError("Set PERSONALAB_BASE_URL or pass base_url")
        if not self.api_key:
            raise ValueError("Set PERSONALAB_API_KEY or pass api_key")

    def generate(self, *, messages: list[dict[str, str]], model: str,
                 temperature: float, max_output_tokens: int) -> ModelResult:
        url = self.base_url + "/chat/completions"
        body = json.dumps({
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_output_tokens,
            "thinking": {"type": "disabled"},
        }, ensure_ascii=False).encode("utf-8")
        request = urllib.request.Request(
            url, data=body, method="POST",
            headers={
                "Authorization": "Bearer " + self.api_key,
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
        )
        last_error = None
        for attempt in range(self.max_retries + 1):
            started = time.perf_counter()
            try:
                with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
                    payload = json.loads(response.read().decode("utf-8"))
                    latency_ms = int((time.perf_counter() - started) * 1000)
                    choices = payload.get("choices") or []
                    if not choices:
                        raise ProviderError("Provider response contains no choices")
                    text = choices[0].get("message", {}).get("content")
                    if not isinstance(text, str):
                        raise ProviderError("Provider response has no text message content")
                    usage = payload.get("usage") or {}
                    return ModelResult(
                        text=text,
                        provider="openai-compatible",
                        model=str(payload.get("model") or model),
                        latency_ms=latency_ms,
                        input_tokens=usage.get("prompt_tokens"),
                        output_tokens=usage.get("completion_tokens"),
                        finish_reason=choices[0].get("finish_reason"),
                        request_id=payload.get("id") or response.headers.get("x-request-id"),
                        empirical=True,
                    )
            except urllib.error.HTTPError as exc:
                last_error = exc
                retryable = exc.code == 429 or 500 <= exc.code <= 599
                if not retryable or attempt >= self.max_retries:
                    detail = exc.read().decode("utf-8", errors="replace")[:1000]
                    raise ProviderError(f"HTTP {exc.code}: {detail}") from exc
            except (urllib.error.URLError, TimeoutError) as exc:
                last_error = exc
                if attempt >= self.max_retries:
                    raise ProviderError(f"Network failure after {attempt + 1} attempt(s): {exc}") from exc
            if self.retry_backoff_seconds:
                time.sleep(self.retry_backoff_seconds * (2 ** attempt))
        raise ProviderError(f"Provider request failed: {last_error}")
