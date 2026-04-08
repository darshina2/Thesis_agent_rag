from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct

client = QdrantClient("localhost", port=6333)

COLLECTION_NAME = "pdf_docs"

def init_db():
    # client.recreate_collection(
    #     collection_name=COLLECTION_NAME,
    #     vectors_config=VectorParams(size=384, distance=Distance.COSINE),
    # )
    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE),
        )


import uuid

def store_embeddings(chunks, embeddings, filename):
    points = [
        PointStruct(
            id=str(uuid.uuid4()),
            vector=embeddings[i].tolist(),
            payload={
                "text": chunks[i],
                "source": filename
            }
        )
        for i in range(len(chunks))
    ]

    client.upsert(collection_name=COLLECTION_NAME, points=points)