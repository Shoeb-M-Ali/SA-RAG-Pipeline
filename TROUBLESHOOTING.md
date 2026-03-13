# Troubleshooting Guide

Solutions to common issues with the Private PDF RAG Pipeline.

## Installation Issues

### "python3: command not found"

**Problem:** Python is not installed or not in PATH.

**Solution:**
- Install Python from [python.org](https://www.python.org/downloads/)
- Or use a package manager:
  - macOS: `brew install python3`
  - Ubuntu: `sudo apt install python3`

### "pip: command not found"

**Problem:** pip is not installed.

**Solution:**
```bash
python3 -m ensurepip --upgrade
# or
python3 -m pip --version
```

### "No module named 'app'"

**Problem:** Python cannot find the app module.

**Solution:**
Use the module syntax to run:
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Do NOT run `python app/main.py` directly.

## Ollama Issues

### "Error: llama server not found"

**Problem:** Ollama is not running.

**Solution:**
```bash
ollama serve
```

### "model not found"

**Problem:** Required model not pulled.

**Solution:**
```bash
ollama pull mxbai-embed-large
ollama pull llama3.1:8b-instruct-q4_K_M
```

### Ollama running but not responding

**Check if Ollama is running:**
```bash
curl http://localhost:11434
```

**Restart Ollama:**
```bash
# Stop current instance
pkill ollama

# Start fresh
ollama serve
```

## Memory Issues

### "Out of memory" or "CUDA out of memory"

**Problem:** Not enough RAM/VRAM.

**Solutions:**

1. Close other applications
2. Use a smaller LLM model:
   ```bash
   ollama pull llama3.1:4b
   ```
   Then update `app/rag.py`:
   ```python
   llm = OllamaLLM(model="llama3.1:4b")
   ```

3. Reduce TOP_K in `app/config.py`:
   ```python
   TOP_K = 3  # Reduced from 6
   ```

### High memory usage

**Solution:** Only run one instance of Ollama:
```bash
ps aux | grep ollama
pkill ollama
ollama serve
```

## PDF Issues

### "PDF not parsing correctly"

**Problem:** PDF is scanned (image-only) or corrupted.

**Solutions:**

1. Use a text-based PDF
2. Convert scanned PDF to text first (using OCR tools)
3. Verify PDF can be opened in a PDF reader

### "File too large"

**Problem:** PDF file is too big.

**Solution:**
- Split PDF into smaller files
- Increase FastAPI upload limit in `app/main.py`:
  ```python
  from fastapi import FastAPI, UploadFile, File, Form
  
  @app.post("/upload")
  async def upload_pdf(file: UploadFile = File(...), max_size: int = Form(100)):
      # Add file size validation
  ```

## API Issues

### "Internal Server Error"

**Check server logs:**
Look at the terminal running uvicorn for error messages.

**Common causes:**
- Ollama not running
- Model not loaded
- Empty PDF

### Slow response

**Possible causes:**
- Large PDF with many chunks
- LLM model loading
- System resources

**Solutions:**
1. Use a faster model
2. Reduce chunk size
3. Use SSD for database

## Database Issues

### "Chroma database locked"

**Problem:** Database is in use by another process.

**Solution:**
- Stop any running instances
- Delete lock file:
  ```bash
  rm -f data/chroma_db/*.lock
  ```

### Clear all data

**To reset the vector database:**
```bash
rm -rf data/chroma_db/*
rm -rf data/uploads/*
```

## Network Issues

### Cannot access http://localhost:8000

**Solutions:**

1. Check if server is running:
   ```bash
   lsof -i :8000
   ```

2. Check firewall settings
3. Try with different host:
   ```bash
   python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
   ```

## Performance Optimization

### Speed up responses

1. Use a smaller/faster model
2. Reduce TOP_K
3. Use SSD storage
4. Increase RAM

### Batch processing

For multiple PDFs, upload them one at a time.

## Getting Help

If you're still stuck:

1. Check the [Issues](https://github.com/YOUR_USERNAME/private-pdf-rag/issues) page
2. Search for similar problems
3. Open a new issue with:
   - Your OS and version
   - Error message
   - Steps to reproduce
