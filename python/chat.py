"""Minimal Chat Completions request using the official OpenAI SDK."""

import os

from openai import OpenAI

api_key = os.environ.get("OAIROUTE_API_KEY")
if not api_key:
    raise SystemExit("Set OAIROUTE_API_KEY first (create one at https://api.oairoute.com/keys)")

client = OpenAI(
    api_key=api_key,
    base_url=os.environ.get("OAIROUTE_BASE_URL", "https://api.oairoute.com/v1"),
)

resp = client.chat.completions.create(
    model=os.environ.get("OAIROUTE_MODEL", "claude-opus-5"),
    messages=[
        {
            "role": "user",
            "content": "Explain what an API gateway does in two sentences.",
        }
    ],
)

print(resp.choices[0].message.content)
if resp.usage:
    print(f"\nusage: {resp.usage.prompt_tokens} in / {resp.usage.completion_tokens} out")
