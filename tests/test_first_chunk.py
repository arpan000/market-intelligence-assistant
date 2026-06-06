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

text = chunks[0]["text"]

print(
    repr(text[:500])
)