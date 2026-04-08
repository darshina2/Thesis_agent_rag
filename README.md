# Thesis RAG - AI PDF Assistant

A Retrieval-Augmented Generation (RAG) system for querying PDF documents using AI. This project implements a full-stack application with a FastAPI backend and Streamlit frontend, utilizing vector embeddings for semantic search and generative AI for answering questions.

## Features

- **PDF Upload and Processing**: Extract text from PDF files and chunk them for efficient retrieval.
- **Vector Search**: Store and query document embeddings using Qdrant vector database.
- **Generative Answers**: Use Google Gemini AI to generate context-aware answers based on retrieved document chunks.
- **Web Interface**: User-friendly Streamlit app for uploading PDFs and asking questions.
- **API Backend**: RESTful API built with FastAPI for extensibility.

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: Streamlit (Python)
- **Vector Database**: Qdrant
- **Embeddings**: Sentence Transformers (paraphrase-MiniLM-L3-v2)
- **Generative AI**: Google Gemini
- **PDF Processing**: PyMuPDF (Fitz)
- **Environment**: Python 3.13 with virtual environment

## Prerequisites

- Python 3.13+
- Qdrant vector database (running locally on port 6333)
- Google Gemini API key
- Virtual environment (already set up in `env/`)

## Installation

1. **Clone or navigate to the project directory**:
   ```
   cd D:\OVGU\DE\Projects\Thesis_RAG
   ```

2. **Activate the virtual environment**:
   ```
   env\Scripts\activate
   ```

3. **Install dependencies** (if not already installed):
   The project uses the following key packages:
   - fastapi
   - uvicorn
   - streamlit
   - qdrant-client
   - sentence-transformers
   - google-generativeai
   - pymupdf (fitz)
   - requests

   Install them via pip:
   ```
   pip install fastapi uvicorn streamlit qdrant-client sentence-transformers google-generativeai pymupdf requests
   ```

4. **Set up Qdrant**:
   - Download and run Qdrant locally (default port 6333).
   - Ensure it's accessible at `localhost:6333`.

5. **Configure API Key**:
   - Set your Google Gemini API key as an environment variable:
     ```
     set gemini_API_Key=your_api_key_here
     ```
   - Alternatively, add it to your environment variables.

## Usage

### Running the Application

1. **Start the FastAPI backend**:
   ```
   uvicorn src.main:app --reload
   ```
   The API will be available at `http://localhost:8000`.

2. **Start the Streamlit frontend** (in a new terminal):
   ```
   streamlit run src/app.py
   ```
   The web app will open at `http://localhost:8501`.

### Using the Application

1. **Upload a PDF**:
   - In the Streamlit app, upload a PDF file.
   - Click "Process PDF" to extract text, generate embeddings, and store them in Qdrant.

2. **Ask Questions**:
   - Enter a question in the text input.
   - Adjust the `top_k` slider to control the number of retrieved chunks (default: 3).
   - Click "Get Answer" to retrieve relevant context and generate an AI-powered response.

### API Endpoints

- **POST /upload**: Upload and process a PDF file.
  - Body: Multipart form with `file` (PDF).
  - Response: Confirmation with number of chunks processed.

- **GET /ask**: Query the system.
  - Query Parameters: `query` (string), `top_k` (int, default 3).
  - Response: JSON with query, answer, and retrieved context.

## Project Structure

```
Thesis_RAG/
├── env/                    # Virtual environment
├── src/
│   ├── app.py              # Streamlit frontend
│   ├── main.py             # FastAPI backend
│   ├── db.py               # Qdrant database operations
│   ├── embedding.py        # Embedding generation
│   ├── pdf_utils.py        # PDF text extraction and chunking
│   └── rag.py              # Retrieval and generation logic
└── README.md               # This file
```

## Configuration

- **Embedding Model**: Configured to use `paraphrase-MiniLM-L3-v2` on CPU. Change in `embedding.py` if needed.
- **Vector Dimensions**: Set to 384 for the chosen model. Adjust in `db.py` if using a different model.
- **Chunk Size**: Text is chunked into 300 words with 50-word overlap. Modify in `pdf_utils.py`.

## Troubleshooting

- **Qdrant Connection**: Ensure Qdrant is running on `localhost:6333`.
- **API Key Issues**: Verify the `gemini_API_Key` environment variable is set correctly.
- **Port Conflicts**: If ports 8000 or 8501 are in use, change them in the run commands.
- **Dependencies**: If imports fail, ensure all packages are installed in the virtual environment.

## License

This project is part of a thesis work. Please refer to the thesis documentation for licensing details.

## Contributing

As this is a thesis project, contributions are not currently accepted. However, feel free to fork and adapt for your own use.