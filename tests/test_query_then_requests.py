# tests/test_query_then_requests.py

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

import requests


collection = get_collection()

query_embedding = generate_embedding(
    "Tesla business priorities"
)

print(
    "EMBEDDING DONE"
)

response = requests.get(
    "https://httpbin.org/get"
)

print(
    "REQUEST DONE"
)

print(
    response.status_code
)