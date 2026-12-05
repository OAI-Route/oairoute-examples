# Cherry Studio

Cherry Studio supports custom OpenAI-compatible providers.

## Setup

1. Open **Settings → Model providers → Add**.
2. Fill in:
   - **Provider name**: `OAIRoute`
   - **Provider type**: `OpenAI`
   - **API address**: `https://api.oairoute.com/v1`
   - **API key**: your OAIRoute key
3. Click **Manage** and add model IDs manually, for example `claude-sonnet-5-5`, `gpt-4o-mini`, `deepseek-v4-pro`.
4. Start a chat and select the model from the dropdown.

The `/v1` suffix is required and there must be no trailing slash.

## Image models

GPT Image and most non-Volcengine image models use the same `https://api.oairoute.com/v1` provider.

Seedream and Seedance use `https://ark.oairoute.com/v1` with a **separate key** from [ark.oairoute.com](https://ark.oairoute.com). Add a second provider entry for them.

## Verify

```bash
curl https://api.oairoute.com/v1/models \
  -H "Authorization: Bearer $OAIROUTE_API_KEY"
```

## Common failures

- **401** — the key was copied with whitespace, or it is an ark key.
- **404 model not found** — the ID is wrong; check the catalog.
- **Slow replies** — shorten the context or switch to a smaller model.

Full guide: https://docs.oairoute.com/integrations/cherry-studio
