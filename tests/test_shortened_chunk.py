import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from ingestion.processors.document_processor import (
    process_documents
)

from rag.embeddings.gemini_embedding import (
    generate_embedding
)

chunks = process_documents(
    "uploads"
)

text = chunks[0]["text"][:300]

print(
    f"Length: {len(text)}"
)

embedding = generate_embedding(
    text
)

print(
    f"Embedding Length: {len(embedding)}"
)