# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-03

Initial release.

### Added
- Knowledge base of three generic, publicly-known best-practice guides
  written for this project: fiber/OTDR troubleshooting, AI-server rack
  bring-up, and network connectivity troubleshooting.
- Heading-aware Markdown chunking (`rag_ops/chunking.py`) that preserves
  source file and section heading on every chunk for citations.
- Pure-Python TF-IDF retrieval (`rag_ops/retrieval.py`) with cosine
  similarity ranking — no external dependencies.
- CLI (`rag_ops/cli.py`) that answers a question with the top matching guide
  excerpts, each with a `[Source: file — heading | relevance score]`
  citation.
- Retrieval tests (`tests/test_retrieval.py`), worked examples in
  `examples/sample_qa.md`, architecture notes under `docs/`, and a GitHub
  Actions CI workflow.
