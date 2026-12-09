"""Chat and streaming with the OpenAI Python SDK, pointed at Paranine."""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://sovereign.paranine.com/v1",
    api_key=os.environ["P9_API_KEY"],
)
MODEL = os.getenv("P9_CHAT_MODEL", "paranine/qwen4-35b-a3b")

# 1. A normal request
reply = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a helpful assistant. Keep answers short."},
        {"role": "user", "content": "Explain what an API key is in two sentences."},
    ],
)
print(reply.choices[0].message.content)
print(f"\n[tokens used: {reply.usage.total_tokens}]\n")

# 2. Streaming, word by word
stream = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Give me 3 FYP ideas that use speech in Urdu."}],
    stream=True,
)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
