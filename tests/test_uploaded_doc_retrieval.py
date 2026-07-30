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

results = retrieve_documents(
    "What does Microsoft say about AI?"
)

print(results)