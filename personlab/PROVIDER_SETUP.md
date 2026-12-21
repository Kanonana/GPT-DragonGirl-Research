# OpenAI-Compatible Provider Setup

PersonaLab includes an opt-in OpenAI-compatible adapter. It does not make a request until a caller explicitly constructs the provider and invokes `generate()`.

## Environment variables

Linux/macOS:
```bash
export PERSONALAB_BASE_URL="https://your-provider.example/v1"
export PERSONALAB_API_KEY="YOUR_KEY"
```

PowerShell:
```powershell
$env:PERSONALAB_BASE_URL = "https://your-provider.example/v1"
$env:PERSONALAB_API_KEY = "YOUR_KEY"
```

Never place API keys in source files, JSON configs, GitHub commits, screenshots, or experiment manifests. Use a dedicated low-budget key with provider-side spending limits when available.

## Example

```python
from personlab.persona_lab.openai_compatible import OpenAICompatibleProvider

provider = OpenAICompatibleProvider(timeout_seconds=60, max_retries=2)
result = provider.generate(
    messages=[{"role": "user", "content": "Hello"}],
    model="YOUR_EXACT_MODEL_ID",
    temperature=0.2,
    max_output_tokens=256,
)
print(result.text)
print(result.input_tokens, result.output_tokens, result.request_id)
```

## Cost and experiment controls

- No live request is made by the unit tests; the provider test uses a mocked HTTP response.
- Do not run batch experiments until the model, exact version, decoding parameters, and maximum task count are frozen.
- Run one task manually first, inspect the result and usage, then approve a small pilot batch.
- The adapter records token usage and latency, but does not estimate monetary cost because provider pricing changes and differs by model. Add a dated price table before reporting cost.
- Retry policy is bounded and applies only to 429, 5xx, and network errors. Invalid requests and other 4xx responses fail immediately.
- The provider is OpenAI-compatible, not guaranteed to work with every vendor-specific extension.
