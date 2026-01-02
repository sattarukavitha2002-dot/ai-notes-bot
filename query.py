import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

print("Loading model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Loading FAISS index...")
index = faiss.read_index("index.faiss")

with open("metadata.pkl", "rb") as f:
    texts, pages = pickle.load(f)

# THIS LINE WAS MISSING
question = input("Ask a question: ")

q_vec = model.encode([question]).astype("float32")
D, I = index.search(q_vec, k=3)

print("\nAnswer from notes:\n")

for idx in I[0]:
    print(f"(Page {pages[idx]}) {texts[idx][:300]}...\n")
