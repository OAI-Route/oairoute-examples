import OpenAI from "openai";

const apiKey = process.env.OAIROUTE_API_KEY;
if (!apiKey) {
  console.error("Set OAIROUTE_API_KEY first");
  process.exit(1);
}

const client = new OpenAI({
  apiKey,
  baseURL: process.env.OAIROUTE_BASE_URL ?? "https://api.oairoute.com/v1",
});
const model = process.env.OAIROUTE_MODEL ?? "claude-opus-5";

const tools = [
  {
    type: "function",
    function: {
      name: "get_weather",
      description: "Get the current weather for a city",
      parameters: {
        type: "object",
        properties: {
          city: { type: "string", description: "City name" },
        },
        required: ["city"],
      },
    },
  },
];

const messages = [
  { role: "user", content: "What is the weather in Shanghai? Use the tool." },
];

const first = await client.chat.completions.create({
  model,
  messages,
  tools,
  tool_choice: "auto",
});

const message = first.choices[0].message;
if (!message.tool_calls?.length) {
  console.log(message.content ?? "(the model did not call a tool)");
  process.exit(0);
}

messages.push({
  role: "assistant",
  content: message.content,
  tool_calls: message.tool_calls,
});

const WEATHER = { Shanghai: { temperature_c: 22, condition: "clear" } };

for (const call of message.tool_calls) {
  const args = JSON.parse(call.function.arguments || "{}");
  const city = args.city ?? "unknown";
  const result = WEATHER[city] ?? { temperature_c: null, condition: "unknown" };
  console.log(`tool ${call.function.name}(${city}) ->`, result);
  messages.push({
    role: "tool",
    tool_call_id: call.id,
    content: JSON.stringify(result),
  });
}

const second = await client.chat.completions.create({ model, messages, tools });
console.log("\nfinal:", second.choices[0].message.content);
