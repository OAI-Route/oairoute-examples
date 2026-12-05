#!/usr/bin/env bash
# Function/tool calling. The model returns tool_calls; your code runs the tool
# and sends the result back. This script shows the first half only.
set -euo pipefail

: "${OAIROUTE_API_KEY:?Set OAIROUTE_API_KEY first}"
BASE_URL="${OAIROUTE_BASE_URL:-https://api.oairoute.com/v1}"
MODEL="${OAIROUTE_MODEL:-claude-opus-5}"

curl -sS "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $OAIROUTE_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$MODEL\",
    \"messages\": [
      {\"role\": \"user\", \"content\": \"What is the weather in Shanghai? Use the tool.\"}
    ],
    \"tools\": [
      {
        \"type\": \"function\",
        \"function\": {
          \"name\": \"get_weather\",
          \"description\": \"Get the current weather for a city\",
          \"parameters\": {
            \"type\": \"object\",
            \"properties\": {
              \"city\": {\"type\": \"string\", \"description\": \"City name\"}
            },
            \"required\": [\"city\"]
          }
        }
      }
    ],
    \"tool_choice\": \"auto\"
  }"
echo
