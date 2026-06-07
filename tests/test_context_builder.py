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
    "Tesla strategy"
)

print("\nRAW RETRIEVAL RESULT\n")
print(results)

context = build_context(
    results
)

print(
    "\nGENERATED CONTEXT\n"
)

print(
    context
)