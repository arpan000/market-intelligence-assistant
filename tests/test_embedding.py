import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from rag.embeddings.gemini_embedding import generate_embedding


sample_text = """
Tesla battery strategy focuses on manufacturing scale,
energy density improvements and cost reduction.
"""

embedding = generate_embedding(sample_text)

print("\nEmbedding Generated Successfully\n")

print(f"Vector Length: {len(embedding)}")

print("\nFirst 10 Values:\n")

print(embedding[:10])