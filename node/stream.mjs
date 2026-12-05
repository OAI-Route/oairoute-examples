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

const stream = await client.chat.completions.create({
  model: process.env.OAIROUTE_MODEL ?? "claude-opus-5",
  stream: true,
  messages: [{ role: "user", content: "Count from 1 to 10, one number per line." }],
});

for await (const chunk of stream) {
  const delta = chunk.choices?.[0]?.delta?.content;
  if (delta) process.stdout.write(delta);
}

process.stdout.write("\n");
