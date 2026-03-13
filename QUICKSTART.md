# Quick Start Guide

Get your Private PDF RAG running in 5 minutes!

## TL;DR (Fastest Way)

```bash
# 1. Clone
git clone https://github.com/YOUR_USERNAME/private-pdf-rag.git
cd private-pdf-rag

# 2. Setup
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Pull models
ollama pull mxbai-embed-large
ollama pull llama3.1:8b-instruct-q4_K_M

# 4. Run
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000

# 5. Use
curl -X POST -F "file=@document.pdf" http://localhost:8000/upload
curl "http://localhost:8000/ask?q=What+is+this+about"
```

## What Just Happened?

1. **Upload** - PDF is processed, text extracted, chunked, and stored as vectors
2. **Query** - Your question is matched against chunks, relevant context retrieved
3. **Answer** - LLM generates answer using only the retrieved context

## Next Steps

- Read the full [SETUP.md](SETUP.md) for detailed instructions
- Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) if issues arise
- Explore the code in `app/` directory
- Customize `app/config.py` for your needs

## Example Use Cases

- **Research papers** - Ask questions about academic papers
- **Company docs** - Internal knowledge base
- **Legal documents** - Contract analysis
- **Personal notes** - Search through your notes
