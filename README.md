# FastAPI PDF RAG with Google Gemini

A simple **Retrieval-Augmented Generation (RAG)** application built using FastAPI, LangChain, HuggingFace Embeddings, and Google Gemini.

This project allows users to ask questions about PDF documents through a REST API. It retrieves relevant information from the PDF and generates answers using Google's Gemini model.

## Features

- PDF document loading using PyMuPDFLoader.
- Text splitting using RecursiveCharacterTextSplitter.
- Text embeddings using HuggingFace Sentence Transformers.
- In-memory vector storage.
- Semantic similarity-based document retrieval.
- Google Gemini integration for answer generation.
- FastAPI REST API endpoint.
- Request validation using Pydantic.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- LangChain
- HuggingFace Embeddings
- Sentence Transformers
- Google Gemini
- Pydantic
- PyMuPDF

## Project Structure

```text
fastapi-pdf-rag-gemini/
│
├── data/
│   └── sample.pdf
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/riturajsinghgour14/fastapi-rag-system.git
```

### 2. Navigate to Project Directory

```bash
cd fastapi-pdf-rag-gemini
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory.

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the value with your Google Gemini API key.

### 6. Add PDF Document

Place your PDF document inside the `data` directory.

```text
data/sample.pdf
```

### 7. Run FastAPI Server

```bash
uvicorn main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

## API Endpoints

### POST /ask

Accepts a question and returns an answer based on the PDF document.

**Request Body:**

```json
{
  "question": "What is this document about?"
}
```

**Successful Response:**

```json
{
  "status": "success",
  "result": "The document explains ..."
}
```

## API Documentation

FastAPI provides interactive API documentation.

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

You can test the `/ask` endpoint directly through Swagger UI or Postman.

## RAG Pipeline

The application follows these steps:

1. **Document Loading:** Loads the PDF using PyMuPDFLoader.
2. **Text Splitting:** Splits the document into smaller chunks using RecursiveCharacterTextSplitter.
3. **Embeddings:** Converts text chunks into numerical vectors using HuggingFace Embeddings.
4. **Vector Storage:** Stores embeddings in InMemoryVectorStore.
5. **Retrieval:** Retrieves the top 2 relevant document chunks based on the user's question.
6. **Prompt Engineering:** Combines the retrieved context with the user's question.
7. **LLM Generation:** Google Gemini generates an answer using the retrieved context.
8. **API Response:** FastAPI returns the generated answer.

## Architecture

```text
             PDF Document
                   |
                   v
            PyMuPDFLoader
                   |
                   v
          Text Splitter
                   |
                   v
         HuggingFace Embeddings
                   |
                   v
          In-Memory Vector Store
                   |
                   v
             Retriever
                   |
                   v
             User Question
                   |
                   v
             RAG Prompt
                   |
                   v
             Google Gemini
                   |
                   v
             Final Answer
                   |
                   v
              FastAPI
                   |
                   v
             JSON Response
```

## Important Notes

- The PDF file must exist at `data/sample.pdf`.
- The Google Gemini API key must be configured in `.env`.
- The vector database is stored in memory and is recreated whenever the application restarts.
- The application uses the top 2 relevant document chunks for retrieval.
- Answers are generated based on the retrieved PDF context.
- Never upload your `.env` file or API keys to GitHub.

## Future Improvements

- Support multiple PDF documents.
- Add persistent vector databases such as FAISS or ChromaDB.
- Add conversation history.
- Implement authentication.
- Add streaming responses.
- Deploy the API using cloud hosting.

## Author

**Rituraj Singh Gour**

GitHub: https://github.com/riturajsinghgour14

---

If you find this project useful, consider giving it a star!
