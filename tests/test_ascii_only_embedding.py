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

ascii_text = "".join(
    ch
    for ch in text
    if ord(ch) < 128
)

print(
    f"Original Length: {len(text)}"
)

print(
    f"ASCII Length: {len(ascii_text)}"
)

embedding = generate_embedding(
    ascii_text[:300]
)

print(
    f"Embedding Length: {len(embedding)}"
)