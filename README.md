# AI-Powered Desktop Search Engine & Crawler

An advanced Python-based desktop crawler that uses **Data Science** techniques for indexing and **Modern AI (RAG)** for answering queries based on local documents.

## 🚀 Features
*   **Multi-format Support:** Crawls and reads `.txt`, `.pdf`, and `.docx` files.
*   **Smart Indexing:** Uses an Inverted Index and NLTK-based Preprocessing (Tokenization, Stemming, Stop-word removal).
*   **TF-IDF Ranking:** Implements a mathematical scoring logic to find the most relevant documents.
*   **RAG (Retrieval-Augmented Generation):** Integrates Hugging Face Transformers (`distilbert-base-cased-distilled-squad`) to provide direct answers from your documents.

## 🛠️ Tech Stack
*   **Python**
*   **NLP:** NLTK
*   **AI Models:** Hugging Face Transformers
*   **Data Handling:** PyPDF2, python-docx
