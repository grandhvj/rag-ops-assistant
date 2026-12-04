# RAG Ops Assistant — Data Center Troubleshooting

![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-blue)

A personal portfolio retrieval-augmented generation (RAG) project by **Varun Raj Grandhi**
that answers data center operations questions from a small knowledge base of **generic,
publicly-known best-practice guides** written for this project, and **cites the exact source
section for every answer**.

## Architecture

```mermaid
flowchart TD
    A[knowledge_base/*.md<br/>generic best-practice guides] --> B[Chunking<br/>by heading + paragraph<br/>rag_ops/chunking.py]
    B --> C[TF-IDF index<br/>pure Python · cosine similarity<br/>rag_ops/retrieval.py]
    D[CLI question] --> C
    C --> E[Top matching guide sections]
    E --> F[Grounded answer<br/>every excerpt cited:<br/>source file — heading — relevance]
```

See [docs/architecture.md](docs/architecture.md) for design decisions, data flow, and trade-offs.

## Tech stack
Python (standard library only for the core) · TF-IDF retrieval · Markdown knowledge base.
Production extension path (documented, not required to run): swap TF-IDF for embedding-based
retrieval (OpenAI / sentence-transformers) with a vector database (Chroma / FAISS / Pinecone),
and add an LLM generation step that answers strictly from the retrieved, cited chunks.

## Project structure

```
rag-ops-assistant/
├── .github/workflows/ci.yml     # CI: retrieval tests + CLI smoke test (Python 3.11/3.12)
├── docs/
│   └── architecture.md          # Design decisions, data flow, trade-offs
├── examples/
│   └── sample_qa.md             # Real CLI runs with citations, captured verbatim
├── knowledge_base/
│   ├── connectivity-troubleshooting.md
│   ├── fiber-otdr-troubleshooting.md
│   └── gb300-rack-bringup.md    # Generic AI-server rack bring-up guide
├── rag_ops/
│   ├── __init__.py
│   ├── chunking.py              # Heading-aware Markdown chunking
│   ├── retrieval.py             # Pure-Python TF-IDF index + cosine search
│   └── cli.py                   # Command-line question answering
├── tests/
│   └── test_retrieval.py        # Retrieval tests
├── requirements.txt
├── CHANGELOG.md
└── README.md
```

## How to run
```bash
python -m rag_ops.cli "How do I troubleshoot a fiber optic connectivity issue with OTDR?"
python tests/test_retrieval.py
```

## Sample output

Real output from the CLI (full runs in [examples/sample_qa.md](examples/sample_qa.md)):

```
Question: How do I troubleshoot a fiber optic connectivity issue with OTDR?

Answer (grounded in the generic best-practice knowledge base):
- Use an OTDR (Optical Time Domain Reflectometer) when a fiber link shows loss, intermittent connectivity, or a complete outage. OTDR testing sends light pulses down the fiber and measures reflections to locate breaks, bends, bad splices, and dirty connectors, and to measure loss over distance.
  [Source: fiber-otdr-troubleshooting.md — When to Use OTDR Testing | relevance 0.248]
- If the issue is not resolved at the physical and link layers, open or update a ticket with the symptoms, the checks already performed, OTDR or test results if fiber is involved, and the affected rack and port. Manage the ticket through resolution and record the root cause.
  [Source: connectivity-troubleshooting.md — Escalation and Tickets | relevance 0.195]
- Strip and cleave the fiber cleanly, align the cores in the fusion splicer, protect the splice with a heat-shrink sleeve, and route the splice in the tray without tight bends. Always test the splice with the OTDR after completion and document the loss value.
  [Source: fiber-otdr-troubleshooting.md — Fiber Splicing Best Practice | relevance 0.123]
```

## Why this project
Technicians lose time hunting through documentation during an outage. A RAG assistant that
retrieves the right generic guide section instantly — with citations a reader can verify —
is a practical application of AI/ML to operations support.

## Roadmap / Future improvements
- Embedding-based retrieval (sentence-transformers) alongside TF-IDF, with a comparison of recall on a small evaluation set
- Optional LLM generation step that answers strictly from the retrieved chunks while preserving citations
- Persist the index to a vector store (Chroma/FAISS) for larger knowledge bases
- A simple web UI (Streamlit/FastAPI) on top of the same retrieval core
- More generic guides (power/PDU basics, cooling, cable management) and metadata filtering by topic

## Contributing
Contributions, issues, and suggestions are welcome — feel free to open an issue or a pull request.

> **Disclaimer:** This is a personal portfolio project. All data is **synthetic / sample data**
> generated for demonstration only, and all content reflects generic, publicly-known industry
> best practice. It is **not affiliated with, endorsed by, or using data, procedures, or
> information from any employer**.

## License
MIT — see [LICENSE](LICENSE).
