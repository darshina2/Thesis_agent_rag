from sentence_transformers import SentenceTransformer

# model = SentenceTransformer("all-MiniLM-L6-v2")
model = SentenceTransformer("paraphrase-MiniLM-L3-v2",     device="cpu")

def get_embeddings(texts):
    return model.encode(texts, batch_size=32)
