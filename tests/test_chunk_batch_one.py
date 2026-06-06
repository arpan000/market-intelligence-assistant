import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from ingestion.processors.document_processor import (
    process_documents
)

from rag.embeddings.gemini_embedding import (
    generate_embeddings_batch
)

chunks = process_documents(
    "uploads"
)

text = chunks[0]["text"][:300]

print(
    f"Length: {len(text)}"
)

embeddings = generate_embeddings_batch(
    [text]
)

print(
    f"Returned: {len(embeddings)}"
)

print(
    f"Vector Length: {len(embeddings[0])}"
)