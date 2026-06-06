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

text = chunks[0]["text"]

clean_text = "".join(
    ch for ch in text
    if ord(ch) >= 32
)

print(
    f"Original: {len(text)}"
)

print(
    f"Cleaned: {len(clean_text)}"
)

embedding = generate_embedding(
    clean_text[:300]
)

print(
    f"Embedding Length: {len(embedding)}"
)