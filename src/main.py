from fastapi import FastAPI, UploadFile, File
from pdf_utils import extract_text_from_pdf, chunk_text
from embedding import get_embeddings
from db import init_db, store_embeddings
from rag import generate_answer

app = FastAPI()

init_db()


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    text = extract_text_from_pdf(file.file)
    chunks = chunk_text(text)

    embeddings = get_embeddings(chunks)
    store_embeddings(chunks, embeddings, file.filename)

    return {"message": "PDF processed", "chunks": len(chunks)}

@app.get("/ask")
def ask(query: str, top_k: int = 3):
    answer, context = generate_answer(query, top_k)
    return {
        "query": query,
        "answer": answer,
        "retrieved_context": context
    }