import json, os, urllib.request
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer

class Index:
    def __init__(self, folder=None):
        folder = Path(folder) if folder else Path(__file__).resolve().parent.parent / "data"
        self.chunks = [{"source": f.name, "text": p.strip()}
                       for f in sorted(folder.glob("*.md"))
                       for p in f.read_text(encoding="utf-8").split("\n\n") if p.strip()]
        if not self.chunks:
            raise ValueError(f"No .md documents in {folder}")
        texts = [c["text"] for c in self.chunks]
        name = os.getenv("EMBED_MODEL")  # optional semantic search
        if name:
            from sentence_transformers import SentenceTransformer
            model = SentenceTransformer(name)
            vectors = model.encode(texts, normalize_embeddings=True)
            self.score = lambda q: vectors @ model.encode(q, normalize_embeddings=True)
        else:
            vec = TfidfVectorizer(stop_words="english")
            matrix = vec.fit_transform(texts)
            self.score = lambda q: (matrix @ vec.transform([q]).T).toarray().ravel()

    def search(self, query, k=3, min_score=0.1):
        ranked = sorted(zip(self.score(query), self.chunks), key=lambda x: -x[0])
        return [{**c, "score": round(float(s), 3)} for s, c in ranked[:k] if s >= min_score]

def answer(question, hits):
    if not hits:
        return "I don't know based on these documents."
    url = os.getenv("LLM_URL")  # any OpenAI-compatible chat endpoint, e.g. Ollama
    if not url:
        return hits[0]["text"]
    context = "\n".join(f"[{h['source']}] {h['text']}" for h in hits)
    body = {"model": os.getenv("LLM_MODEL", "llama3.1"), "messages": [
        {"role": "system", "content": "Answer only from the context and cite sources. If it is not there, say you don't know."},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}]}
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {os.getenv('LLM_API_KEY', '')}"}
    req = urllib.request.Request(url, json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=60) as res:
        return json.load(res)["choices"][0]["message"]["content"]
