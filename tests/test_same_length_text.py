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

This report discusses research and development,
technical performance, responsible AI,
economics, science, medicine,
education, policy and governance.

The purpose of this report is to provide
a comprehensive overview of AI progress
and adoption across industries.
""" * 3

print(
    f"Length: {len(text)}"
)

embedding = generate_embedding(
    text[:300]
)

print(
    f"Embedding Length: {len(embedding)}"
)