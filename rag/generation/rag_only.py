# from rag.retrieval.retriever import (
#     retrieve_documents
# )

# from rag.generation.context_builder import (
#     build_context
# )

# from services.groq_service import (
#     generate_response
# )

# from rag.generation.source_formatter import (
#     extract_sources
# )


# def ask_rag(question):

#     results = retrieve_documents(
#         question
#     )

#     context = build_context(
#         results
#     )

#     prompt = f"""
# You are a Market Intelligence Assistant.

# Use ONLY the provided context.

# Context:

# {context}

# Question:

# {question}

# Answer:
# """

#     answer = generate_response(
#         prompt
#     )

#     sources = extract_sources(
#         results
#     )

#     return {
#         "answer": answer,
#         "sources": sources
#     }


from rag.retrieval.retriever import (
    retrieve_documents
)

from rag.generation.context_builder import (
    build_context
)

from services.groq_service import (
    generate_response
)

from rag.generation.source_formatter import (
    extract_sources
)


def ask_rag(
    question,
    company=None
):

    results = retrieve_documents(
        query=question,
        company=company,
        top_k=10
    )

    context = build_context(
        results
    )

    prompt = f"""
You are a professional Market Intelligence Assistant.

Instructions:

- Answer ONLY using the provided context.
- If the answer is not available in the context, clearly say so.
- Do NOT invent facts.
- Give concise business-focused answers.

Context:

{context}

Question:

{question}

Answer:
"""

    answer = generate_response(
        prompt
    )

    sources = extract_sources(
        results
    )

    return {
        "answer": answer,
        "sources": sources
    }