#!/usr/bin/env bash
# GPT Image generation. This endpoint returns Base64 in data[0].b64_json,
# not a URL, so the script decodes it to out.png.
set -euo pipefail

: "${OAIROUTE_API_KEY:?Set OAIROUTE_API_KEY first}"
BASE_URL="${OAIROUTE_BASE_URL:-https://api.oairoute.com/v1}"

curl -sS "$BASE_URL/images/generations" \
  -H "Authorization: Bearer $OAIROUTE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-image-2.5-flare",
    "prompt": "A small blue hexagonal route icon on a clean white background, flat vector style",
    "size": "1:1",
    "resolution": "1k"
  }' \
  | python3 -c 'import base64, json, sys; data = json.load(sys.stdin); open("out.png", "wb").write(base64.b64decode(data["data"][0]["b64_json"])); print("wrote out.png")'
