📘 AI Notes Q&A Bot (Local RAG System)

A local Retrieval-Augmented Generation (RAG) project that answers questions strictly from user-provided PDF notes, without using any paid APIs or internet access.

This project demonstrates the core working of real GenAI systems:
chunking → embeddings → vector search → grounded answers.

🚀 Why this project matters

Shows understanding of RAG fundamentals, not just prompting

Prevents hallucination by answering only from notes

Runs 100% locally (₹0 cost)

Mirrors how real-world GenAI products work internally

If you can explain chunking + retrieval, you understand GenAI basics.

🧠 What this bot does

Takes a PDF notes file

Breaks it into small text chunks

Converts chunks into vector embeddings

Stores them in FAISS (vector database)

Accepts a user question

Retrieves the most relevant chunks

Displays answers only from the notes

If the answer is not in the notes, the system does not guess.

🛠️ Tech Stack

Python

FAISS (vector search)

sentence-transformers (embeddings)

pypdf (PDF text extraction)

NumPy

No OpenAI API. No paid services.

📁 Project Structure
ai-notes-bot/
│
├── data/
│   └── notes.pdf          # Input PDF notes
│
├── ingest.py              # Builds vector index from PDF
├── query.py               # Ask questions from notes
├── index.faiss            # FAISS vector database
├── metadata.pkl           # Chunk text + page numbers
├── venv/                  # Virtual environment
└── README.md

⚙️ Setup Instructions (Windows)
1️⃣ Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

2️⃣ Install dependencies
pip install pypdf sentence-transformers faiss-cpu numpy

3️⃣ Add your notes

Place your PDF file here:

data/notes.pdf


⚠️ The PDF must contain real text, not scanned images.

🧩 Step 1: Build AI Memory (Ingestion)

Run:

python ingest.py


This will:

Read the PDF

Split text into chunks

Convert chunks to embeddings

Store them in FAISS

After success, these files will appear:

index.faiss
metadata.pkl

❓ Step 2: Ask Questions

Run:

python query.py


You will see:

Ask a question:


Now type a question that exists in your notes, for example:

What is an embedded system?


The bot retrieves relevant chunks and prints answers from the PDF only, along with page numbers.

✅ Example Output
Answer from notes:

(Page 3) An embedded system is a dedicated computer system designed to perform a specific task...

🔍 Key Concepts Demonstrated

Chunking – breaking large text into searchable pieces

Embeddings – converting text into numerical vectors

Vector similarity search – semantic retrieval using FAISS

Context grounding – answers come only from retrieved data