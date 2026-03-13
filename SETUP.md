# Setup Guide

A step-by-step guide to set up the Private PDF RAG Pipeline.

## Prerequisites

### 1. Install Ollama

**macOS:**
```bash
brew install ollama
```

**Linux/WSL2:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Download from [ollama.ai](https://ollama.ai/download)

### 2. Verify Ollama Installation

```bash
ollama --version
```

### 3. Pull Required Models

```bash
# Embeddings model (creates text vectors for semantic search)
ollama pull mxbai-embed-large

# LLM model (generates answers)
ollama pull llama3.1:8b-instruct-q4_K_M
```

Verify models:
```bash
ollama list
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/private-pdf-rag.git
cd private-pdf-rag
```

### 2. Create Virtual Environment

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (CMD):**
```cmd
python -m venv .venv
.venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Ollama (if not running)

```bash
ollama serve
```

In a new terminal, verify it's running:
```bash
curl http://localhost:11434
```

## Running the Application

### Start the Server

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**With auto-reload (development):**
```bash
python -m uvicorn app.main:app --reload
```

### Access the API

**Base URL:** http://localhost:8000

**Interactive Documentation:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Testing

### Upload a PDF

```bash
curl -X POST -F "file=@./my-document.pdf" http://localhost:8000/upload
```

### Ask a Question

```bash
curl "http://localhost:8000/ask?q=What+is+the+main+topic+of+this+document"
```

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| RAM | 8GB | 16GB |
| Storage | 10GB | 20GB |
| OS | macOS 12+, Ubuntu 20.04+, Windows 11 | Latest |

## Port Configuration

Default port is `8000`. To change:

```bash
python -m uvicorn app.main:app --port 9000
```

## First Time Setup Checklist

- [ ] Ollama installed
- [ ] Models pulled
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Server starts successfully
- [ ] PDF uploads successfully
- [ ] Questions return answers
