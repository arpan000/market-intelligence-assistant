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

from rag.generation.context_builder import (
    build_context
)

results = retrieve_documents(
    "What are Tesla's key business priorities?"
)

context = build_context(
    results
)

print(
    "CONTEXT GENERATED"
)

print(
    len(context)
)