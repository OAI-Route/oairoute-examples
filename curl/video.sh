#!/usr/bin/env bash
# Seedance video task on the ark domain. The key and balance are separate
# from the api domain. Submit, then poll the matching query path.
set -euo pipefail

: "${ARK_API_KEY:?Set ARK_API_KEY first (create one at https://ark.oairoute.com)}"
ARK_BASE_URL="${ARK_BASE_URL:-https://ark.oairoute.com/v1}"
MODEL="${ARK_VIDEO_MODEL:-seedance-2.5}"

SUBMIT=$(curl -sS "$ARK_BASE_URL/video/generations" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$MODEL\",
    \"prompt\": \"A lighthouse on a sea cliff at sunrise, slow push-in\",
    \"duration\": 5,
    \"size\": \"1280x720\"
  }")

echo "$SUBMIT"
TASK_ID=$(printf '%s' "$SUBMIT" | python3 -c 'import json, sys; print(json.load(sys.stdin)["id"])')
echo "task: $TASK_ID"

for i in $(seq 1 60); do
  OUT=$(curl -sS "$ARK_BASE_URL/video/generations/$TASK_ID" \
    -H "Authorization: Bearer $ARK_API_KEY")
  STATUS=$(printf '%s' "$OUT" | python3 -c 'import json, sys; print(json.load(sys.stdin).get("status", ""))')
  echo "[$i] $STATUS"
  case "$STATUS" in
    completed|failed|cancelled) break ;;
  esac
  sleep 8
done

printf '%s\n' "$OUT"
