"""A full tool-call round trip: model -> tool_calls -> your result -> final answer."""

import json
import os

from openai import OpenAI

api_key = os.environ.get("OAIROUTE_API_KEY")
if not api_key:
    raise SystemExit("Set OAIROUTE_API_KEY first")

client = OpenAI(
    api_key=api_key,
    base_url=os.environ.get("OAIROUTE_BASE_URL", "https://api.oairoute.com/v1"),
)
model = os.environ.get("OAIROUTE_MODEL", "claude-opus-5")

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name"},
                },
                "required": ["city"],
            },
        },
    }
]

messages = [
    {"role": "user", "content": "What is the weather in Shanghai? Use the tool."}
]

first = client.chat.completions.create(
    model=model,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)
message = first.choices[0].message

if not message.tool_calls:
    print(message.content or "(the model did not call a tool)")
    raise SystemExit(0)

messages.append(
    {
        "role": "assistant",
        "content": message.content,
        "tool_calls": [call.model_dump() for call in message.tool_calls],
    }
)

# Replace this with a real implementation.
WEATHER = {"Shanghai": {"temperature_c": 22, "condition": "clear"}}

for call in message.tool_calls:
    args = json.loads(call.function.arguments or "{}")
    city = args.get("city", "unknown")
    result = WEATHER.get(city, {"temperature_c": None, "condition": "unknown"})
    print(f"tool {call.function.name}({city}) -> {result}")
    messages.append(
        {
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(result),
        }
    )

second = client.chat.completions.create(model=model, messages=messages, tools=tools)
print("\nfinal:", second.choices[0].message.content)
