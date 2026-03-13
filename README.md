# Private PDF RAG Pipeline

[![Python](https://img.shields.io/badge/Python-3.11+-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green)](https://fastapi.tiangolo.com/)
[![Ollama](https://img.shields.io/badge/Ollama-Local-purple)](https://ollama.ai/)
[![Chroma](https://img.shields.io/badge/Chroma-VectorDB-orange)](https://www.trychroma.com/)

A free, local RAG (Retrieval Augmented Generation) pipeline to upload PDFs, embed them, chunk into vectors, and perform semantic search using Ollama + Chroma. Build your own Private GPT for documents.

## Features

- **100% Free** - No API costs, runs locally
- **PDF Upload** - Drag & drop any PDF document
- **Semantic Search** - Find relevant content using natural language
- **Private & Secure** - All data stays on your machine
- **Easy Setup** - Get running in minutes

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  Upload PDF │ ──► │  Extract     │ ──► │  Chunk     │
└─────────────┘     │  Text        │     │  Text      │
                    └──────────────┘     └──────────────┘
                                                │
                                                ▼
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  Response   │ ◄── │  LLM         │ ◄── │  Similarity │
│  + Sources  │     │  (llama3.1)  │     │  Search     │
└─────────────┘     └──────────────┘     └──────────────┘
                                                │
                    ┌──────────────┐             │
                    │  Chroma DB   │ ◄───────────┘
                    │  (Vectors)   │
                    └──────────────┘
```

## Tech Stack

| Component | Technology | Cost |
|-----------|------------|------|
| API | FastAPI | Free |
| Embeddings | Ollama (mxbai-embed-large) | Free |
| LLM | Ollama (llama3.1:8b) | Free |
| Vector Store | Chroma (local SQLite) | Free |
| PDF Parsing | pypdf | Free |

## Quick Start (5 Minutes)

### Prerequisites

- **macOS** / **Linux** / **Windows (WSL2)**
- **Ollama** installed ([Download](https://ollama.ai/))
- **8GB+ RAM** recommended

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/private-pdf-rag.git
cd private-pdf-rag
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Pull Ollama Models

```bash
# Embeddings model (~166MB)
ollama pull mxbai-embed-large

# LLM model (~4.7GB)
ollama pull llama3.1:8b-instruct-q4_K_M
```

### Step 5: Run the Server

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The server will start at **http://localhost:8000**

### Step 6: Use the API

**Upload a PDF:**
```bash
curl -X POST -F "file=@/path/to/your/document.pdf" http://localhost:8000/upload
```

**Ask a question:**
```bash
curl "http://localhost:8000/ask?q=What+is+this+document+about"
```

**API Documentation:**
Open http://localhost:8000/docs for interactive Swagger UI.

## Project Structure

```
private-pdf-rag/
├── app/
│   ├── __init__.py           # Package marker
│   ├── config.py             # Configuration settings
│   ├── vectorstore.py        # Chroma vector store setup
│   ├── ingest.py             # PDF ingestion & chunking
│   ├── rag.py                # RAG query logic
│   └── main.py               # FastAPI application
├── data/
│   ├── uploads/              # Uploaded PDFs storage
│   └── chroma_db/            # Chroma vector database
├── requirements.txt          # Python dependencies
├── .gitignore                # Git ignore patterns
├── LICENSE                   # MIT License
└── README.md                 # This file
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/upload` | Upload a PDF file |
| GET | `/ask` | Query the RAG system |

### Example Response

```json
{
  "answer": "This document discusses RAG pipelines...",
  "sources": [
    {"filename": "document.pdf", "chunk": 0},
    {"filename": "document.pdf", "chunk": 5}
  ]
}
```

## Configuration

Edit `app/config.py` to customize:

```python
CHUNK_SIZE = 500        # Characters per chunk
CHUNK_OVERLAP = 80      # Overlap between chunks
TOP_K = 6               # Number of chunks to retrieve
```

## Troubleshooting

### "No module named 'app'"
Use module syntax: `python -m uvicorn app.main:app`

### Ollama not running
Start Ollama: `ollama serve`

### Out of memory
- Close other applications
- Use a smaller model (e.g., `llama3.1:4b`)
- Reduce `TOP_K` in config

### PDF not parsing correctly
Ensure PDF is text-based (not scanned images)

## Development

**Run with auto-reload:**
```bash
python -m uvicorn app.main:app --reload
```

**Deactivate virtual environment:**
```bash
deactivate
```

**Clean up completely:**
```bash
rm -rf .venv data/
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Acknowledgments

- [LangChain](https://python.langchain.com/) - RAG framework
- [Ollama](https://ollama.ai/) - Local LLM inference
- [Chroma](https://www.trychroma.com/) - Vector database

---

**Note:** This is a demo/learning project. For production use, consider adding:
- User authentication
- File validation & virus scanning
- Rate limiting
- Error handling & logging
- Database backups
