import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from ingestion.processors.document_processor import (
    process_documents
)

from rag.vectorstore.ingestion_pipeline import (
    ingest_chunks
)

chunks = process_documents(
    "uploads"
)

chunks = [
    chunk
    for chunk in chunks
    if chunk["source"] != "ai_index_report_2026.pdf"
]

print(
    f"\nTotal Available Chunks: {len(chunks)}"
)

stored = ingest_chunks(
    chunks
)

print(
    f"\nStored Chunks: {stored}"
)