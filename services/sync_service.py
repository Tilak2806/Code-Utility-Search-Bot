from database.pinecone_db import index
from services.embedding_service import create_embedding

def sync_document(doc):

    text = (
        doc["title"]
        + " "
        + doc["description"]
    )

    vector = create_embedding(text)

    index.upsert(
        vectors=[
            (
                str(doc["_id"]),
                vector,
                {
                    "title": doc["title"],
                    "description": doc["description"]
                }
            )
        ]
    )

    print(
        f"Synced {doc['_id']}"
    )