import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

print("START")

from rag.embeddings.local_embedding import (
    generate_embedding
)

print("IMPORTED")

embedding = generate_embedding(
    "Tesla battery strategy"
)

print(
    f"Length: {len(embedding)}"
)