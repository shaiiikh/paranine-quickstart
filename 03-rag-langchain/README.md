# 03: RAG with LangChain

Embeds the files in `docs/` with `paranine/qwen3-embedding`, finds the chunks that match your question and answers with sources. Both models run on the PK endpoint.

```bash
cd 03-rag-langchain
pip install -r requirements.txt
python rag.py "When is the mid evaluation?"
```

To use your own notes, drop `.txt` or `.md` files into `docs/`. The sample handbook is made-up data, there only to show the flow.

Already have a RAG app on OpenAI? Change `base_url`, `api_key` and the two model names, and add `check_embedding_ctx_length=False` to `OpenAIEmbeddings`. That last one makes LangChain send plain text instead of OpenAI token ids.
