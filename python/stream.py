"""Streaming deltas. Print as they arrive instead of waiting for the full answer."""

import os

from openai import OpenAI

api_key = os.environ.get("OAIROUTE_API_KEY")
if not api_key:
    raise SystemExit("Set OAIROUTE_API_KEY first")

client = OpenAI(
    api_key=api_key,
    base_url=os.environ.get("OAIROUTE_BASE_URL", "https://api.oairoute.com/v1"),
)

stream = client.chat.completions.create(
    model=os.environ.get("OAIROUTE_MODEL", "claude-opus-5"),
    stream=True,
    messages=[
        {
            "role": "user",
            "content": "Count from 1 to 10, one number per line.",
        }
    ],
)

for chunk in stream:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)

print()
