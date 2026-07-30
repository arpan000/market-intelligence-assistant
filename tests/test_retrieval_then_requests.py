import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from rag.retrieval.retriever import (
    retrieve_documents
)

import requests

print("STEP 1")

retrieve_documents(
    "Tesla AI"
)

print("STEP 2")

response = requests.get(
    "https://httpbin.org/get",
    timeout=30
)

print("STEP 3")

print(
    response.status_code
)