#!/usr/bin/env bash
# Vision input using the OpenAI image_url content block.
set -euo pipefail

: "${OAIROUTE_API_KEY:?Set OAIROUTE_API_KEY first}"
BASE_URL="${OAIROUTE_BASE_URL:-https://api.oairoute.com/v1}"
MODEL="${OAIROUTE_MODEL:-claude-opus-5}"
IMAGE_URL="${OAIROUTE_IMAGE_URL:-https://www.oairoute.com/brand/og-cover.png}"

curl -sS "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $OAIROUTE_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$MODEL\",
    \"messages\": [
      {
        \"role\": \"user\",
        \"content\": [
          {\"type\": \"text\", \"text\": \"Describe this image in one sentence.\"},
          {\"type\": \"image_url\", \"image_url\": {\"url\": \"$IMAGE_URL\"}}
        ]
      }
    ]
  }"
echo
