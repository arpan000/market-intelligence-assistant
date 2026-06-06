from google import genai

from config.settings import GEMINI_API_KEY


client = genai.Client(
    api_key=GEMINI_API_KEY
)


def generate_embedding(text):

    text = (
        text.encode(
            "ascii",
            errors="ignore"
        )
        .decode()
        .strip()
    )

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )

    return response.embeddings[0].values

# def generate_embeddings_batch(texts):

#     cleaned_texts = []

#     for text in texts:

#         cleaned_text = (
#             text.encode(
#                 "ascii",
#                 errors="ignore"
#             )
#             .decode()
#             .strip()
#         )

#         cleaned_texts.append(
#             cleaned_text
#         )

#     response = client.models.embed_content(
#         model="gemini-embedding-001",
#         contents=cleaned_texts
#     )

#     return [
#         embedding.values
#         for embedding in response.embeddings
#     ]
# def generate_embeddings_batch(texts):

#     cleaned_texts = []

#     for text in texts:

#         cleaned_text = (
#             text.encode(
#                 "ascii",
#                 errors="ignore"
#             )
#             .decode()
#             .strip()
#         )

#         cleaned_texts.append(
#             cleaned_text
#         )

#     print("Before Gemini API")

#     response = client.models.embed_content(
#         model="gemini-embedding-001",
#         contents=cleaned_texts
#     )

#     print("After Gemini API")

#     return [
#         embedding.values
#         for embedding in response.embeddings
#     ]

def generate_embeddings_batch(texts):

    embeddings = []

    for index, text in enumerate(texts):

        print(
            f"Embedding {index+1}/{len(texts)}"
        )

        cleaned_text = (
            text.encode(
                "ascii",
                errors="ignore"
            )
            .decode()
            .strip()
        )

        response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=cleaned_text
        )

        embeddings.append(
            response.embeddings[0].values
        )

    return embeddings