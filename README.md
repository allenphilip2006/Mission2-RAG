# Mission 2: Retrieval-Augmented Generation (RAG)

## Overview

This project demonstrates a Retrieval-Augmented Generation (RAG) pipeline using LangChain, Hugging Face Embeddings, ChromaDB, and the Groq Llama 3.3 language model.

The application loads a PDF document, splits it into smaller chunks, converts the chunks into vector embeddings, stores them in a Chroma vector database, retrieves the most relevant information for a user's query, and generates an answer using a Large Language Model (LLM).

---

## Features

- Load PDF documents using PyPDFLoader
- Split documents into smaller chunks
- Generate embeddings using Hugging Face
- Store embeddings in ChromaDB
- Retrieve relevant document chunks
- Generate answers using Groq Llama 3.3
- Modular Python implementation

---

## Technologies Used

- Python 3.11
- LangChain
- ChromaDB
- Hugging Face Embeddings
- Groq API
- PyPDF
- python-dotenv

---

## Project Structure

```
Mission2-RAG/
│
├── screenshots/
│   ├── output1.png
│   ├── output2.png
│   ├── output3.png
│   └── vector_db.png
│
├── ai_notes.pdf
├── main.py
├── rag.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## How It Works

1. Load a PDF document.
2. Split the document into manageable chunks.
3. Generate vector embeddings for each chunk.
4. Store the embeddings in ChromaDB.
5. Retrieve the most relevant chunks for a user's question.
6. Send the retrieved context to the Groq LLM.
7. Display the generated answer.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Mission2-RAG.git
```

Navigate to the project folder:

```bash
cd Mission2-RAG
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Run the application:

```bash
python main.py
```

---

## Sample Questions

- What is Artificial Intelligence?
- Explain Machine Learning.
- What are the applications of AI?
- What are the advantages of AI?
- What is Natural Language Processing?

---

## Sample Output

```
============================================================
RAG System Ready
============================================================

Ask a question about the PDF:
What is Artificial Intelligence?

Answer:

Artificial Intelligence is a branch of computer science that focuses on creating systems capable of performing tasks that normally require human intelligence.
```

---

## Future Improvements

- Support multiple PDF documents
- Add a web interface using Streamlit
- Use FAISS as an alternative vector database
- Enable chat history for conversational RAG

---

## Author

Allen Philip

Mission 2 – Retrieval-Augmented Generation (RAG)