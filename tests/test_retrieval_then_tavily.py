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

from services.tavily_service import (
    search_web
)

print("STEP 1")

retrieve_documents(
    "Tesla AI"
)

print("STEP 2")

results = search_web(
    "Tesla AI"
)

print("STEP 3")

print(
    len(
        results["results"]
    )
)