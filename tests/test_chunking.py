import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ingestion.processors.document_processor import process_documents

documents = process_documents("uploads")

print(f"\nDocuments Found: {len(documents)}\n")

total_chunks = 0

for doc in documents:

    print("=" * 60)

    print(f"Source: {doc['source']}")

    print(f"Chunks: {doc['chunk_count']}")

    total_chunks += doc["chunk_count"]

print("\n")
print(f"Total Chunks Created: {total_chunks}")