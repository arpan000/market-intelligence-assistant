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


generate_embedding(
    "Hello world"
)

print(
    "EMBEDDING COMPLETE"
)

response = requests.get(
    "https://httpbin.org/get"
)

print(
    "REQUEST SUCCESS"
)

print(
    response.status_code
)