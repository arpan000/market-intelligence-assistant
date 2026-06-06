import chromadb


def get_chroma_client():

    client = chromadb.PersistentClient(
        path="vector_db"
    )

    return client


def get_collection():

    client = get_chroma_client()

    collection = client.get_or_create_collection(
        name="market_intelligence"
    )

    return collection