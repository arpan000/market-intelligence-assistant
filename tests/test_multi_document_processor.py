import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ingestion.processors.document_processor import process_documents

documents = process_documents("uploads")

print(f"\nDocuments Found: {len(documents)}\n")

for doc in documents:

    print("=" * 60)

    print(f"Source: {doc['source']}")

    print(f"Characters: {len(doc['text'])}")

    print(doc["text"][:200])

    print("\n")