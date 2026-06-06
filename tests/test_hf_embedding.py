import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from rag.embeddings.hf_embedding import (
    generate_embedding
)

embedding = generate_embedding(
    "Tesla battery strategy"
)

print(
    f"Vector Length: {len(embedding)}"
)

print(
    embedding[:5]
)