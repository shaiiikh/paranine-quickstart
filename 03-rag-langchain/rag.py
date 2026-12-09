"""A small RAG app on Paranine: embed your notes, retrieve the right ones, answer with sources.

Put .txt or .md files in ./docs, then run:  python rag.py "your question"
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

BASE_URL = "https://sovereign.paranine.com/v1"
KEY = os.environ["P9_API_KEY"]

embeddings = OpenAIEmbeddings(
    base_url=BASE_URL,
    api_key=KEY,
    model=os.getenv("P9_EMBED_MODEL", "paranine/qwen3-embedding"),
    # Send plain text, not OpenAI token ids, so any OpenAI-compatible server understands it.
    check_embedding_ctx_length=False,
)
llm = ChatOpenAI(
    base_url=BASE_URL,
    api_key=KEY,
    model=os.getenv("P9_CHAT_MODEL", "paranine/qwen4-35b-a3b"),
    temperature=0,
)

# 1. Load and split the documents
docs_dir = Path(__file__).parent / "docs"
documents = [
    Document(page_content=p.read_text(encoding="utf-8"), metadata={"source": p.name})
    for p in sorted(docs_dir.glob("*"))
    if p.suffix in {".txt", ".md"}
]
chunks = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100).split_documents(documents)

# 2. Embed them into an in-memory index
store = InMemoryVectorStore.from_documents(chunks, embeddings)

# 3. Retrieve and answer
question = " ".join(sys.argv[1:]) or "When is the FYP mid evaluation and what do I need to submit?"
hits = store.similarity_search(question, k=3)
context = "\n\n".join(f"[{d.metadata['source']}]\n{d.page_content}" for d in hits)

answer = llm.invoke(
    [
        ("system", "Answer only from the context. If the answer is not there, say you don't know. "
                   "End with the file names you used, like (source: notes.md)."),
        ("user", f"Context:\n{context}\n\nQuestion: {question}"),
    ]
)
print(answer.content)
