import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from rag.vectorstore.chroma_manager import (
    get_collection
)

from rag.embeddings.local_embedding import (
    generate_embedding
)

print("STEP 1")

collection = get_collection()

print("STEP 2")

embedding = generate_embedding(
    "Tesla AI"
)

print("STEP 3")

results = collection.query(
    query_embeddings=[
        embedding
    ],
    n_results=5
)

print("STEP 4")

print(
    results.keys()
)