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
    "Microsoft AI investment",
    "Tata Motors EV roadmap"
]

embeddings = generate_embeddings_batch(
    texts
)

print(
    f"Embeddings Returned: {len(embeddings)}"
)