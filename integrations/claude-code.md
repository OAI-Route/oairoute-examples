# Claude Code

Claude Code speaks the Anthropic Messages protocol. OAIRoute exposes `/v1/messages`, so the only changes are the base URL and the token.

## Setup

```bash
export ANTHROPIC_BASE_URL="https://api.oairoute.com"
export ANTHROPIC_AUTH_TOKEN="sk-..."
claude "Hello"
```

`ANTHROPIC_BASE_URL` must **not** include `/v1`; Claude Code appends `/v1/messages` itself.

Windows PowerShell:

```powershell
[Environment]::SetEnvironmentVariable("ANTHROPIC_BASE_URL", "https://api.oairoute.com", "User")
[Environment]::SetEnvironmentVariable("ANTHROPIC_AUTH_TOKEN", "sk-...", "User")
```

Reopen the terminal after setting user variables.

## Pick a model

```bash
claude --model claude-sonnet-5-5 "Review this function"
```

## Verify

```bash
curl https://api.oairoute.com/v1/messages \
  -H "Authorization: Bearer $OAIROUTE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-sonnet-5-5","max_tokens":64,"messages":[{"role":"user","content":"hi"}]}'
```

## Common failures

- **401** — `ANTHROPIC_AUTH_TOKEN` is not set in the current shell. Check with `echo $ANTHROPIC_AUTH_TOKEN`.
- **404** — `ANTHROPIC_BASE_URL` includes `/v1`. Remove it.
- **Tool calls fail** — some models support `tool_use` better than others. Try `claude-sonnet-5-5`.

Full guide: https://docs.oairoute.com/integrations/claude-code
