from services.embedding_service import create_embedding
from database.pinecone_db import index

def semantic_search(query):

    vector = create_embedding(query)

    results = index.query(
        vector=vector,
        top_k=5,
        include_metadata=True
    )

    return results