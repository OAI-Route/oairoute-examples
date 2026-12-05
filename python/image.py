"""GPT Image generation. The endpoint returns Base64, not a URL."""

import base64
import os

import requests

api_key = os.environ.get("OAIROUTE_API_KEY")
if not api_key:
    raise SystemExit("Set OAIROUTE_API_KEY first")

base_url = os.environ.get("OAIROUTE_BASE_URL", "https://api.oairoute.com/v1")

payload = {
    "model": "gpt-image-2.5-flare",
    "prompt": "A small blue hexagonal route icon on a clean white background, flat vector style",
    "size": "1:1",
    "resolution": "1k",
}

res = requests.post(
    f"{base_url}/images/generations",
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    },
    json=payload,
    timeout=180,
)
res.raise_for_status()
data = res.json()

image = data["data"][0]["b64_json"]
with open("out.png", "wb") as fh:
    fh.write(base64.b64decode(image))

print(f"wrote out.png ({data.get('size', '?')}, {data.get('output_format', '?')})")
