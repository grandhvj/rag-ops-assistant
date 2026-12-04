# RAG Ops Assistant — Data Center Troubleshooting

A personal portfolio retrieval-augmented generation (RAG) project by **Varun Raj Grandhi**
that answers data center operations questions from a small knowledge base of **generic,
publicly-known best-practice guides** written for this project, and **cites the exact source
section for every answer**.

## Architecture
```
knowledge_base/*.md  (generic best-practice guides: fiber/OTDR, AI-server rack bring-up, connectivity troubleshooting)
    -> Chunking (by heading + paragraph, rag_ops/chunking.py)
    -> TF-IDF index (pure Python, rag_ops/retrieval.py — cosine similarity)
    -> CLI query -> top matching guide sections -> grounded, cited answer
```

## Tech stack
Python (standard library only for the core) - TF-IDF retrieval - Markdown knowledge base.
Production extension path (documented, not required to run): swap TF-IDF for embedding-based
retrieval (OpenAI / sentence-transformers) with a vector database (Chroma / FAISS / Pinecone),
and add an LLM generation step that answers strictly from the retrieved, cited chunks.

## How to run
```bash
python -m rag_ops.cli "How do I troubleshoot a fiber optic connectivity issue with OTDR?"
python tests/test_retrieval.py
```

## Example Q&A
```
Question: How do I troubleshoot a fiber optic connectivity issue with OTDR?
Answer (grounded in the ops knowledge base):
- Use an OTDR ... to locate breaks, bends, bad splices, and dirty connectors...
  [Source: fiber-otdr-troubleshooting.md — When to Use OTDR Testing | relevance ...]
```

## Why this project
Technicians lose time hunting through documentation during an outage. A RAG assistant that
retrieves the right generic guide section instantly — with citations a reader can verify —
is a practical application of AI/ML to operations support.

> **Disclaimer:** This is a personal portfolio project. All data is **synthetic / sample data**
> generated for demonstration only, and all content reflects generic, publicly-known industry
> best practice. It is **not affiliated with, endorsed by, or using data, procedures, or
> information from any employer**.

## License
MIT
