# Paranine Quickstart

Move an existing AI app to [Paranine](https://paranine.com) in about 5 minutes.

Paranine is an OpenAI-compatible API, billed in PKR from a prepaid balance. If your code already uses the OpenAI SDK, LangChain or a coding agent like OpenCode, you change two things: the base URL and the model name.

## The whole change

```diff
  from openai import OpenAI

  client = OpenAI(
-     api_key=os.getenv("OPENAI_API_KEY"),
+     base_url="https://sovereign.paranine.com/v1",
+     api_key=os.getenv("P9_API_KEY"),
  )

- model = "gpt-4o-mini"
+ model = "paranine/qwen4-35b-a3b"
```

That's it. Your prompts, tool calls and streaming code stay the same.

## Get started

1. Sign up: https://sovereign.paranine.com/dashboard/signup?ref=P9AS6V2
2. Top up your balance and create an API key in the dashboard.
3. Copy `.env.example` to `.env` and paste your key.
4. Pick an example below and run it.

| Folder | What it shows |
| --- | --- |
| [`01-python`](01-python) | OpenAI Python SDK: chat and streaming |
| [`02-node`](02-node) | OpenAI Node SDK: chat |
| [`03-rag-langchain`](03-rag-langchain) | A small RAG app: embeddings, retrieval and answers with sources |
| [`04-opencode`](04-opencode) | Use Paranine models inside the OpenCode coding agent |

## Which model?

Exact ids and prices are on the dashboard's Models page. A few to start with:

| Model id | Good for | Where it runs |
| --- | --- | --- |
| `paranine/qwen4-35b-a3b` | General chat, long documents (1M context) | PK endpoint |
| `paranine/gpt-oss-120b(high)` | Agents, tool calling, coding | PK endpoint |
| `paranine/qwen3.5-9b` | Fast, cheap tasks like checks and labels | PK endpoint |
| `paranine/qwen3-embedding` | Embeddings for RAG and search | PK endpoint |
| `paranine/whisper-large-v3-urdu` | Urdu transcription | PK endpoint |

PK endpoint models keep your prompts in Pakistan. Global models (like DeepSeek, Kimi and GLM) run on partner capacity, and some need access requested from the dashboard.

List every model your key can use:

```bash
curl https://sovereign.paranine.com/v1/models -H "Authorization: Bearer $P9_API_KEY"
```

## Keep your key safe

- Keep it in `.env`. This repo's `.gitignore` already ignores that file.
- Never commit it, paste it into a prompt or show it on a screen share.
- In the dashboard you can give each key a spend cap and limit it to certain models.

## Need help?

Stuck moving your app or your FYP? Message me on [LinkedIn](https://www.linkedin.com/in/ali-shaiiikh). I'm a Paranine Ambassador and happy to get you to your first working call.
