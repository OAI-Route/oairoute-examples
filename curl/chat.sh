#!/usr/bin/env bash
# Minimal Chat Completions request.
set -euo pipefail

: "${OAIROUTE_API_KEY:?Set OAIROUTE_API_KEY first (create one at https://api.oairoute.com/keys)}"
BASE_URL="${OAIROUTE_BASE_URL:-https://api.oairoute.com/v1}"
MODEL="${OAIROUTE_MODEL:-claude-opus-5}"

curl -sS "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $OAIROUTE_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$MODEL\",
    \"messages\": [
      {\"role\": \"user\", \"content\": \"Explain what an API gateway does in two sentences.\"}
    ]
  }"
echo
