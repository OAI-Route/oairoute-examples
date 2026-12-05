# OpenCode

OpenCode reads providers from `~/.config/opencode/opencode.json`.

## Setup

```json
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "oairoute": {
      "npm": "@ai-sdk/openai-compatible",
      "options": {
        "baseURL": "https://api.oairoute.com/v1",
        "apiKey": "YOUR_OAIROUTE_KEY"
      },
      "models": {
        "claude-sonnet-5-5": { "name": "Claude Sonnet 5.5" },
        "gpt-4o-mini": { "name": "GPT-4o mini" }
      }
    }
  }
}
```

Start `opencode`, pick the `oairoute` provider, and send a prompt.

`models` only controls what appears in the picker. You can still call an ID that is not listed.

## Verify

```bash
curl https://api.oairoute.com/v1/models \
  -H "Authorization: Bearer $OAIROUTE_API_KEY"
```

## Common failures

- **Config ignored** — the path is wrong. On macOS/Linux it is `~/.config/opencode/opencode.json`.
- **401** — the key is an ark key, or it is missing.
- **Streaming or tool errors** — `npm` must be `@ai-sdk/openai-compatible` and `baseURL` must end with `/v1`.

Full guide: https://docs.oairoute.com/integrations/opencode
