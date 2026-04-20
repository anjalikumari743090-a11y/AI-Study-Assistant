from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

texts = []
index = faiss.IndexFlatL2(384)

def add_text(text):
    emb = model.encode([text])
    index.add(np.array(emb))
    texts.append(text)

def search(query):
    q_emb = model.encode([query])
    D, I = index.search(np.array(q_emb), k=2)

    results = [texts[i] for i in I[0]]
    return results