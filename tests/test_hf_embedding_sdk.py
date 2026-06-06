import os
from dotenv import load_dotenv

from huggingface_hub import (
    InferenceClient
)

load_dotenv()

client = InferenceClient(
    token=os.getenv(
        "HF_API_TOKEN"
    )
)

embedding = client.feature_extraction(
    "Tesla battery strategy",
    model="sentence-transformers/all-MiniLM-L6-v2"
)

print(
    f"Vector Length: {len(embedding)}"
)

print(
    embedding[:5]
)