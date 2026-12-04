"""CLI: ask a data center ops question, get an answer grounded in the generic best-practice knowledge base, with citations."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from rag_ops.chunking import load_knowledge_base
from rag_ops.retrieval import TfidfIndex

KB = pathlib.Path(__file__).resolve().parents[1] / "knowledge_base"

def answer(question, top_k=3):
    index = TfidfIndex(load_knowledge_base(KB))
    results = index.search(question, top_k=top_k)
    if not results:
        return "No relevant guide section found. Try rephrasing with terms like fiber, OTDR, GB300, rack, or connectivity."
    lines = [f"Question: {question}", "", "Answer (grounded in the generic best-practice knowledge base):"]
    for score, chunk in results:
        excerpt = " ".join(chunk["text"].split())[:600]
        lines.append(f"- {excerpt}")
        lines.append(f"  [Source: {chunk['source']} — {chunk['heading']} | relevance {score:.3f}]")
    return "\n".join(lines)

if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "How do I troubleshoot a fiber optic connectivity issue with OTDR?"
    print(answer(q))
