import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from rag.retrieval.retriever import (
    retrieve_documents
)

query = """
What is Tesla's battery strategy?
"""

results = retrieve_documents(
    query,
    top_k=3
)

print("\nTop Results\n")

for i, document in enumerate(
    results["documents"][0],
    start=1
):

    print("=" * 60)

    print(
        f"Result {i}\n"
    )

    print(
        document[:500]
    )