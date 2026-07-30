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

from services.groq_service import (
    generate_response
)

results = retrieve_documents(
    "What are Tesla's key business priorities?"
)

print(
    "RETRIEVAL COMPLETE"
)

response = generate_response(
    "Say hello"
)

print(
    "GROQ COMPLETE"
)

print(response)