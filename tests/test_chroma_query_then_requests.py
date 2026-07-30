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

import requests

print("STEP 1")

collection = get_collection()

print("STEP 2")

collection.count()

print("STEP 3")

response = requests.get(
    "https://httpbin.org/get",
    timeout=30
)

print("STEP 4")

print(
    response.status_code
)