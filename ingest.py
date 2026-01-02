from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle

reader = PdfReader("data/notes.pdf")

texts = []
pages = []

for i, page in enumerate(reader.pages):
    text = page.extract_text()
    if text:
        chunks = text.split("\n\n")
        for chunk in chunks:
            if len(chunk.strip()) > 50:
                texts.append(chunk)
                pages.append(i + 1)

print("Total chunks:", len(texts))

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(texts)

vectors = np.array(embeddings).astype("float32")

index = faiss.IndexFlatL2(vectors.shape[1])
index.add(vectors)

faiss.write_index(index, "index.faiss")

with open("metadata.pkl", "wb") as f:
    pickle.dump((texts, pages), f)

print("Saved index.faiss and metadata.pkl")
