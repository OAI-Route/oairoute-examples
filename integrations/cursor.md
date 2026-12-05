# Cursor

Cursor can override its OpenAI endpoint. Use the full `/v1` base URL.

## Setup

1. Open **Settings → Models**.
2. Find **OpenAI API Key**.
3. Enable **Override OpenAI Base URL** and enter:
   - Base URL: `https://api.oairoute.com/v1`
   - API key: your OAIRoute key
4. Click **Verify**.
5. Click **Add model** and enter model IDs manually, for example `claude-sonnet-5-5` or `gpt-4o-mini`.

Cursor does not fetch the model list from the endpoint, so every model you want must be added by ID.

## Verify

```bash
curl https://api.oairoute.com/v1/chat/completions \
  -H "Authorization: Bearer $OAIROUTE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"gpt-4o-mini","messages":[{"role":"user","content":"ping"}]}'
```

## Common failures

- **Verify fails** — the base URL is missing `/v1`.
- **Chat works, completion does not** — completion uses a separate model setting. Check that the completion model is also configured and enabled.
- **429** — a shared key is hitting the rate limit. Issue a key per person.

Full guide: https://docs.oairoute.com/integrations/cursor
