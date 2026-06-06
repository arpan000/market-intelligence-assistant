from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

embedding = model.encode(
    "Tesla battery strategy"
)

print(
    f"Vector Length: {len(embedding)}"
)