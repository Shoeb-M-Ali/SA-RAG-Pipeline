from langchain_ollama import OllamaLLM
from app.vectorstore import vs
from app.config import TOP_K

llm = OllamaLLM(model="llama3.1:8b-instruct-q4_K_M")


def query(question: str, top_k: int = TOP_K) -> dict:
    docs = vs.similarity_search(question, k=top_k)

    context = "\n\n".join(
        f"[{d.metadata['filename']}#{d.metadata['chunk']}] {d.page_content}"
        for d in docs
    )

    prompt = (
        "You are a helpful assistant. Use only the context provided.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}\n\n"
        "Answer:"
    )

    return {
        "answer": llm.invoke(prompt),
        "sources": [
            {"filename": d.metadata["filename"], "chunk": d.metadata["chunk"]}
            for d in docs
        ],
    }
