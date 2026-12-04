"""Pure-Python TF-IDF retrieval (cosine similarity) — no external dependencies."""
import math, re
from collections import Counter

def tokenize(text): return re.findall(r"[a-z0-9]+", text.lower())
STOP = set("the a an and or of to in for on with is are be by at from as it this that".split())

class TfidfIndex:
    def __init__(self, chunks):
        self.chunks = chunks
        self.doc_tokens = [[t for t in tokenize(c["text"] + " " + c["heading"]) if t not in STOP] for c in chunks]
        n = len(chunks); df = Counter()
        for toks in self.doc_tokens: df.update(set(toks))
        self.idf = {t: math.log((n + 1) / (c + 1)) + 1 for t, c in df.items()}
        self.vectors = [self._vec(toks) for toks in self.doc_tokens]
    def _vec(self, toks):
        tf = Counter(toks); total = max(len(toks), 1)
        return {t: (c / total) * self.idf.get(t, 1.0) for t, c in tf.items()}
    def search(self, query, top_k=3):
        q = self._vec([t for t in tokenize(query) if t not in STOP])
        scored = []
        for chunk, vec in zip(self.chunks, self.vectors):
            dot = sum(q.get(t, 0) * w for t, w in vec.items())
            nq = math.sqrt(sum(v * v for v in q.values())) or 1
            nv = math.sqrt(sum(v * v for v in vec.values())) or 1
            scored.append((dot / (nq * nv), chunk))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [(s, c) for s, c in scored[:top_k] if s > 0]
