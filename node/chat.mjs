import OpenAI from "openai";

const apiKey = process.env.OAIROUTE_API_KEY;
if (!apiKey) {
  console.error("Set OAIROUTE_API_KEY first (create one at https://api.oairoute.com/keys)");
  process.exit(1);
}

const client = new OpenAI({
  apiKey,
  baseURL: process.env.OAIROUTE_BASE_URL ?? "https://api.oairoute.com/v1",
});

const resp = await client.chat.completions.create({
  model: process.env.OAIROUTE_MODEL ?? "claude-opus-5",
  messages: [
    { role: "user", content: "Explain what an API gateway does in two sentences." },
  ],
});

console.log(resp.choices[0].message.content);
if (resp.usage) {
  console.log(`\nusage: ${resp.usage.prompt_tokens} in / ${resp.usage.completion_tokens} out`);
}
