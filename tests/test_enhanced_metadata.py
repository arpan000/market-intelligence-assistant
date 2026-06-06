import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ingestion.processors.document_processor import process_documents

chunks = process_documents("uploads")

for chunk in chunks[5000:5010]: # [:10] for first 10 chunks, [5000:5010] for a later batch

    print("=" * 60)

    print(chunk["source"])
    print(chunk["category"])
    print(chunk["company"])
    print(chunk["chunk_id"])