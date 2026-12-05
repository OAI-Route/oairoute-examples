"""Seedance video task on the ark domain. Submit, then poll the same path."""

import json
import os
import time

import requests

api_key = os.environ.get("ARK_API_KEY")
if not api_key:
    raise SystemExit("Set ARK_API_KEY first (create one at https://ark.oairoute.com)")

base_url = os.environ.get("ARK_BASE_URL", "https://ark.oairoute.com/v1")
model = os.environ.get("ARK_VIDEO_MODEL", "seedance-2.5")
headers = {"Authorization": f"Bearer {api_key}"}

submit = requests.post(
    f"{base_url}/video/generations",
    headers=headers,
    json={
        "model": model,
        "prompt": "A lighthouse on a sea cliff at sunrise, slow push-in",
        "duration": 5,
        "size": "1280x720",
    },
    timeout=60,
)
submit.raise_for_status()
task = submit.json()
print(json.dumps(task, indent=2))

task_id = task["id"]
for attempt in range(1, 61):
    res = requests.get(
        f"{base_url}/video/generations/{task_id}",
        headers=headers,
        timeout=60,
    )
    res.raise_for_status()
    data = res.json()
    status = data.get("status")
    print(f"[{attempt}] {status}")
    if status in {"completed", "failed", "cancelled"}:
        print(json.dumps(data, indent=2)[:4000])
        break
    time.sleep(8)
