/**
 * Vercel AI SDK pointed at OAIRoute.
 *
 * Install:
 *   npm install ai @ai-sdk/openai
 */

import { createOpenAI } from "@ai-sdk/openai";
import { generateText } from "ai";

const apiKey = process.env.OAIROUTE_API_KEY;
if (!apiKey) {
  throw new Error("Set OAIROUTE_API_KEY first");
}

const oairoute = createOpenAI({
  apiKey,
  baseURL: process.env.OAIROUTE_BASE_URL ?? "https://api.oairoute.com/v1",
});

const { text } = await generateText({
  model: oairoute(process.env.OAIROUTE_MODEL ?? "claude-opus-5"),
  prompt: "Explain what an API gateway does in two sentences.",
});

console.log(text);
