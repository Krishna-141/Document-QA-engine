# 🧠 Document QA Engine (Enterprise RAG)

![Status](https://img.shields.io/badge/Status-Active_Development-green)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![GPU](https://img.shields.io/badge/GPU-RTX_3050-76b900)
![Stack](https://img.shields.io/badge/Stack-PyTorch_|_FAISS_|_FastAPI-orange)

## 📖 Overview
**Document QA Engine** is a high-performance, privacy-focused Retrieval Augmented Generation (RAG) pipeline designed to run on local hardware (consumer GPUs). Unlike basic RAG tutorials, this project implements production-grade features including **Hybrid Search (Dense + Sparse)**, **Re-ranking**, and **Source Grounding**.

It allows users to ingest complex documents (PDF, DOCX) and ask natural language questions, receiving accurate answers cited with specific page numbers.

## 🏗 Architecture
The system follows a modular "Index-Retrieve-Generate" pattern:

1.  **Ingestion:** Parsers extract clean text from raw files (`src/ingest`).
2.  **Indexing:** Text is chunked and embedded using `all-mpnet-base-v2`, then stored in a FAISS Vector DB (`src/retrieval`).
3.  **Retrieval:** Hybrid search finds relevant chunks using Vector Similarity + BM25 Keywords.
4.  **Reranking:** A Cross-Encoder model re-scores results for high precision.
5.  **Generation:** An LLM (Quantized or Cloud-based) synthesizes the answer based *only* on the retrieved context.

## 🛠 Tech Stack
* **Language:** Python 3.11
* **Compute:** PyTorch (CUDA 11.8/12.x optimized for RTX 30 Series)
* **Vector Database:** FAISS (Facebook AI Similarity Search)
* **Embeddings:** SentenceTransformers (Hugging Face)
* **OCR/Parsing:** PDFPlumber, PyMuPDF
* **API/UI:** FastAPI, Streamlit, Docker

## 📂 Project Structure
```text
doc-qa-engine/
├── data/
│   ├── raw/            # PDF/DOCX files go here
│   ├── processed/      # Cleaned JSON/TXT files
│   └── indices/        # FAISS index files (.index)
├── notebooks/          # Jupyter notebooks for experiments
├── src/
│   ├── ingest/         # Parsing & Chunking logic
│   ├── retrieval/      # Embeddings & FAISS Search
│   └── generation/     # LLM Context Construction
├── tests/              # Unit tests
├── .gitignore
├── requirements.txt
└── README.md
