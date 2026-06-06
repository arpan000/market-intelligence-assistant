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


def generate_embedding(text):

    try:

        print(
            f"Text Length: {len(text)}"
        )

        embedding = client.feature_extraction(
            text,
            model="sentence-transformers/all-MiniLM-L6-v2"
        )

        print(
            "Embedding Success"
        )

        return embedding.tolist()

    except Exception as e:

        print(
            "EMBEDDING ERROR:"
        )

        print(e)

        raise


def generate_embeddings_batch(texts):

    embeddings = []

    for index, text in enumerate(texts):

        print(
            f"Embedding {index + 1}/{len(texts)}"
        )

        embedding = generate_embedding(
            text
        )

        embeddings.append(
            embedding
        )

    return embeddings