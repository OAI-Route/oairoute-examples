# Cline (VS Code)

Cline has a native **OpenAI Compatible** provider.

## Setup

1. Install Cline from the VS Code marketplace.
2. Open the Cline sidebar → settings.
3. Set:
   - **API Provider**: `OpenAI Compatible`
   - **Base URL**: `https://api.oairoute.com/v1`
   - **API Key**: your OAIRoute key
   - **Model ID**: `claude-sonnet-5-5` (or any current ID)

Keep the default confirmation prompts for file writes and shell commands.

## Verify

```bash
curl https://api.oairoute.com/v1/chat/completions \
  -H "Authorization: Bearer $OAIROUTE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-sonnet-5-5","messages":[{"role":"user","content":"ping"}]}'
```

## Common failures

- **Stuck on "Thinking"** — the model may not support tool calling. Try `claude-sonnet-5-5` or `gpt-4o-mini`.
- **401** — the key has a trailing space, or it was deleted.
- **404 model not found** — the ID is wrong. Check `GET /v1/models`.

Full guide: https://docs.oairoute.com/integrations/cline
