import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from ingestion.processors.document_processor import (
    process_documents
)

chunks = process_documents(
    "uploads"
)

first_chunk = chunks[0]

print(
    first_chunk["text"]
)