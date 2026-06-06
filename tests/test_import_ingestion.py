import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

print("START")

from rag.vectorstore.ingestion_pipeline import (
    ingest_chunks
)

print("INGESTION IMPORTED")