import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from rag.vectorstore.chroma_manager import get_collection
from rag.embeddings.gemini_embedding import generate_embedding

collection = get_collection()

text = """
Tesla battery strategy focuses on manufacturing scale,
energy density improvements and cost reduction.
"""

embedding = generate_embedding(text)

collection.add(
    ids=["test_chunk_1"],
    embeddings=[embedding],
    documents=[text],
    metadatas=[
        {
            "source": "test.pdf",
            "category": "company_report",
            "company": "tesla",
            "chunk_id": 1
        }
    ]
)

print("Chunk Stored Successfully")