import faiss
from sentence_transformers import SentenceTransformer
from extract import load_pages

def make_chunks(pages, size=150, overlap=30):
    chunks, seen = [], set()
    for page in pages:
        words = page["text"].split()
        for start in range(0, len(words), size - overlap):
            text = " ".join(words[start:start + size])
            if text not in seen:
                seen.add(text)
                chunks.append({"page": page["page"], "text": text})
    return chunks

def build_index():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    chunks = make_chunks(load_pages())
    vectors = model.encode([c["text"] for c in chunks], normalize_embeddings=True)
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    return model, index, chunks

def search(question, model, index, chunks, k=8):
    vector = model.encode([question], normalize_embeddings=True)
    _, ids = index.search(vector, k)
    return [chunks[i] for i in ids[0]]