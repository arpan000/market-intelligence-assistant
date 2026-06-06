import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ingestion.processors.document_processor import process_documents

chunks = process_documents("uploads")

print(f"\nTotal Metadata Chunks: {len(chunks)}\n")

for chunk in chunks[:5]:

    print("=" * 60)

    print(f"Source: {chunk['source']}")

    print(f"Chunk ID: {chunk['chunk_id']}")

    print(chunk["text"][:150])

    print("\n")