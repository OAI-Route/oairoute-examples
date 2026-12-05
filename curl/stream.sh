#!/usr/bin/env bash
# SSE streaming. -N disables curl buffering so deltas appear as they arrive.
set -euo pipefail

: "${OAIROUTE_API_KEY:?Set OAIROUTE_API_KEY first}"
BASE_URL="${OAIROUTE_BASE_URL:-https://api.oairoute.com/v1}"
MODEL="${OAIROUTE_MODEL:-claude-opus-5}"

curl -sS -N "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $OAIROUTE_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$MODEL\",
    \"stream\": true,
    \"messages\": [
      {\"role\": \"user\", \"content\": \"Count from 1 to 10, one number per line.\"}
    ]
  }"
