"""Vision input using the OpenAI image_url content block."""

import os

from openai import OpenAI

api_key = os.environ.get("OAIROUTE_API_KEY")
if not api_key:
    raise SystemExit("Set OAIROUTE_API_KEY first")

client = OpenAI(
    api_key=api_key,
    base_url=os.environ.get("OAIROUTE_BASE_URL", "https://api.oairoute.com/v1"),
)
image_url = os.environ.get(
    "OAIROUTE_IMAGE_URL", "https://www.oairoute.com/brand/og-cover.png"
)

resp = client.chat.completions.create(
    model=os.environ.get("OAIROUTE_MODEL", "claude-opus-5"),
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Describe this image in one sentence."},
                {"type": "image_url", "image_url": {"url": image_url}},
            ],
        }
    ],
)

print(resp.choices[0].message.content)
