# Architecture

This document explains how the RAG Ops Assistant is designed, how a question
flows through it, and the trade-offs behind the main decisions.

## Design goals

1. **Every answer is verifiable.** The assistant never answers from thin air:
   each excerpt in an answer carries a citation (source file + section
   heading + relevance score) so a reader can open the guide and check it.
2. **Zero dependencies for the core.** Retrieval is TF-IDF implemented in pure
   Python (standard library only), so the project runs anywhere Python runs.
3. **A clean upgrade path to "real" RAG.** The retrieval interface is small
   enough that TF-IDF can be swapped for embedding-based retrieval and an LLM
   generation step without changing the CLI or the knowledge base format.

## Data flow

```
knowledge_base/*.md     Generic best-practice guides (Markdown).
        |
        v
chunking.py             Splits each guide into chunks keyed by its section
        |               headings, keeping (source, heading, text) together so
        |               citations survive retrieval.
        v
retrieval.py            TfidfIndex: tokenises chunks, builds TF-IDF vectors,
        |               ranks chunks against the query by cosine similarity.
        v
cli.py                  Takes the top-k chunks, prints each excerpt with its
                        [Source: file — heading | relevance score] citation.
```

## Key decisions and trade-offs

- **TF-IDF instead of embeddings (for now).** TF-IDF is transparent — you can
  see exactly which terms drove a match — and needs no API key, model
  download, or vector database. The trade-off is semantic recall: TF-IDF
  misses paraphrases ("link is down" vs "connectivity issue") that an
  embedding model would catch. That is the first roadmap item.
- **Heading-aware chunking.** Chunking on Markdown headings (rather than fixed
  token windows) keeps each chunk topically coherent and gives citations a
  human-meaningful section name. The trade-off is uneven chunk sizes, which
  TF-IDF's length normalisation mostly absorbs.
- **Extractive answers, no generation.** The CLI returns the retrieved
  excerpts themselves instead of asking an LLM to paraphrase them. That makes
  hallucination impossible in this version — the answer *is* the source text —
  at the cost of less fluent, sometimes overlapping excerpts. A grounded
  generation step (answer only from retrieved chunks, keep citations) is the
  documented production extension.
- **Knowledge base as plain Markdown in Git.** Guides are versioned, diffable,
  and editable by anyone who can write Markdown — no CMS or database needed.
  The trade-off is scale: past a few hundred guides, indexing time and the
  lack of metadata filtering would push this to a vector store.

## Extending to production RAG

1. Replace `TfidfIndex` with an embedding index (e.g. sentence-transformers)
   persisted in Chroma/FAISS/Pinecone, keeping the same `search()` contract.
2. Add a generation step that receives only the top-k chunks and is instructed
   to answer strictly from them, preserving the citation format.
3. Add an evaluation set of question/expected-source pairs so retrieval
   quality is measured, not assumed.
