from sentence_transformers import (
    SentenceTransformer
)

model = None


def get_model():

    global model

    if model is None:

        print(
            "Loading Embedding Model..."
        )

        model = SentenceTransformer(
            "all-MiniLM-L6-v2",
            local_files_only=True
        )

        print(
            "Model Loaded Successfully"
        )

    return model


def generate_embedding(text):

    current_model = get_model()

    embedding = current_model.encode(
        text
    )

    return embedding.tolist()


def generate_embeddings_batch(texts):

    current_model = get_model()

    embeddings = current_model.encode(
        texts
    )

    return [
        embedding.tolist()
        for embedding in embeddings
    ]