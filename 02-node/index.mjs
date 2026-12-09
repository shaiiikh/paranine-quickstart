// Chat with the OpenAI Node SDK, pointed at Paranine.
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://sovereign.paranine.com/v1",
  apiKey: process.env.P9_API_KEY,
});
const model = process.env.P9_CHAT_MODEL ?? "paranine/qwen4-35b-a3b";

const reply = await client.chat.completions.create({
  model,
  messages: [
    { role: "system", content: "You are a helpful assistant. Keep answers short." },
    { role: "user", content: "Write a one-line welcome message for a cricket app." },
  ],
});

console.log(reply.choices[0].message.content);
console.log(`\n[tokens used: ${reply.usage?.total_tokens}]`);
