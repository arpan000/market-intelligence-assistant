# from rag.retrieval.retriever import (
#     retrieve_documents
# )

# from rag.generation.context_builder import (
#     build_context
# )

# from services.groq_service import (
#     generate_response
# )


# def ask_question(question):

#     results = retrieve_documents(
#         question
#     )

#     context = build_context(
#         results
#     )

#     prompt = f"""
# You are a Market Intelligence Assistant.

# Use ONLY the provided context to answer.

# If the answer is not available in the context,
# say:

# 'I could not find sufficient information in the uploaded documents.'

# Context:

# {context}

# Question:

# {question}

# Answer:
# """

#     answer = generate_response(
#         prompt
#     )

#     return answer

from rag.retrieval.retriever import (
    retrieve_documents
)

from rag.generation.context_builder import (
    build_context
)

from services.groq_service import (
    generate_response
)


def ask_question(question):

    results = retrieve_documents(
        question
    )

    context = build_context(
        results
    )

    prompt = f"""
You are a Market Intelligence Assistant.

Instructions:
- Use ONLY the provided context.
- Do not make up facts.
- If information is unavailable, say:
  "I could not find sufficient information in the uploaded documents."
- Give a professional and concise answer.

Context:

{context}

Question:

{question}

Answer:
"""

    answer = generate_response(
        prompt
    )

    return answer