import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from rag.embeddings.gemini_embedding import (
    generate_embeddings_batch
)

texts = [
    "Tesla battery strategy",
    "Microsoft cloud growth",
    "Electric vehicle adoption"
]

embeddings = generate_embeddings_batch(
    texts
)

print(
    f"\nEmbeddings Returned: {len(embeddings)}"
)

print(
    f"Vector Length: {len(embeddings[0])}"
)