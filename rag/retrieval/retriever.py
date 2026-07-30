# from rag.vectorstore.chroma_manager import get_collection

# # from rag.embeddings.gemini_embedding import (
# #     generate_embedding
# # )

# from rag.embeddings.local_embedding import (
#     generate_embedding
# )

# # from rag.embeddings.hf_embedding import (
# #     generate_embedding
# # )

# def retrieve_documents(
#     query,
#     top_k=5
# ):

#     collection = get_collection()

#     query_embedding = generate_embedding(
#         query
#     )

#     results = collection.query(
#         query_embeddings=[
#             query_embedding
#         ],
#         n_results=top_k
#     )

#     return results

from rag.vectorstore.chroma_manager import get_collection
from rag.embeddings.local_embedding import generate_embedding


def retrieve_documents(
    query,
    top_k=10,
    company=None
):

    collection = get_collection()

    query_embedding = generate_embedding(query)

    if company:

        print(f"Searching only company: {company}")

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where={
                "company": company
            }
        )

    else:

        print("Searching all documents...")

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

    return results