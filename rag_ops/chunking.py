"""Split markdown documents into retrievable chunks (by heading, then paragraphs)."""
def chunk_document(text, source, max_chars=700):
    chunks, current, heading = [], [], "Introduction"
    def flush():
        body = "\n".join(current).strip()
        if body: chunks.append({"source": source, "heading": heading, "text": body})
    for line in text.splitlines():
        if line.startswith("#"):
            flush(); current = []; heading = line.lstrip("# ").strip()
        elif len("\n".join(current)) > max_chars and not line.strip():
            flush(); current = []
        else:
            current.append(line)
    flush()
    return chunks

def load_knowledge_base(kb_dir):
    import pathlib
    chunks = []
    for p in sorted(pathlib.Path(kb_dir).glob("*.md")):
        chunks.extend(chunk_document(p.read_text(), p.name))
    return chunks
