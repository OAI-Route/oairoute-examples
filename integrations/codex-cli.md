# Codex CLI

Codex CLI reads a provider list from `~/.codex/config.toml` (`%USERPROFILE%\.codex\config.toml` on Windows).

## Setup

```toml
model = "gpt-4o-mini"
model_provider = "oairoute"

[model_providers.oairoute]
name = "oairoute"
base_url = "https://api.oairoute.com/v1"
env_key = "OAIROUTE_API_KEY"
wire_api = "chat"
```

Put the key in the environment variable named by `env_key`:

```bash
export OAIROUTE_API_KEY="sk-..."
codex "Explain this directory"
```

`env_key` is the **name** of the variable, not the key itself. `base_url` must include `/v1` and must not end with a slash.

## Verify

```bash
curl https://api.oairoute.com/v1/models \
  -H "Authorization: Bearer $OAIROUTE_API_KEY"
```

## Common failures

- **401** — the variable is missing, or `env_key` names a different variable. Reopen the terminal.
- **404** — `base_url` is missing `/v1` or has a trailing slash.
- **Tool calls fail** — set `wire_api = "chat"`. Some models have incomplete Responses support.

Full guide: https://docs.oairoute.com/integrations/codex-cli
