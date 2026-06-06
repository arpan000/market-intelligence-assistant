import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from rag.embeddings.gemini_embedding import (
    generate_embedding
)

text = """
Artificial Intelligence Index Report 2026.
The AI Index is an independent initiative
at Stanford HAI.
Governance frameworks and evaluation methods
are struggling to keep pace with AI development.
"""

print(
    f"Length: {len(text)}"
)

embedding = generate_embedding(
    text
)

print(
    f"Embedding Length: {len(embedding)}"
)