import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from rag.embeddings.local_embedding import (
    generate_embedding
)

import requests

print("STEP 1")

generate_embedding(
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