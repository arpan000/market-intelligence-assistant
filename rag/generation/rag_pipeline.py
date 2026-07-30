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

# from prompt_toolkit import prompt

# the below file is the last runned file.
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

# def ask_question(question):
#     print("STEP 1")
#     results = retrieve_documents(
#         question
#     )
#     print("STEP 2")
#     context = build_context(
#         results
#     )
#     print("STEP 3")
#     prompt = f"""
# You are a Market Intelligence Assistant.

# Instructions:
# - Use ONLY the provided context.
# - Do not make up facts.
# - If information is unavailable, say:
#   "I could not find sufficient information in the uploaded documents."
# - Give a professional and concise answer.

# Context:

# {context}

# Question:

# {question}

# Answer:
# """
#     # print("BEFORE GROQ")
#     print("STEP 4")
#     print(generate_response)
#     print(type(generate_response))
#     answer = generate_response(
#         prompt
#     )
#     print("STEP 5")
#     # print("AFTER GROQ")

#     sources = extract_sources(
#         results
#     )
#     print("STEP 6")
#     # print("AFTER SOURCE EXTRACTION")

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

from services.tavily_service import (
    search_web
)

from services.news_context_builder import (
    build_news_context
)


def ask_question(question):

    print("STEP 1 - DOCUMENT RETRIEVAL")

    results = retrieve_documents(
        question
    )

    document_context = build_context(
        results
    )

    print("STEP 2 - TAVILY SEARCH")

    tavily_results = search_web(
        question
    )

    news_context = build_news_context(
        tavily_results
    )

    print("STEP 3 - BUILDING COMBINED CONTEXT")

    combined_context = f"""
DOCUMENT CONTEXT

{document_context}


CURRENT MARKET NEWS

{news_context}
"""

    print(
        "COMBINED CONTEXT LENGTH:",
        len(combined_context)
    )

    prompt = f"""
You are a Market Intelligence Assistant.

Instructions:

- Use both uploaded document context and current market news.
- Prioritize uploaded documents when conflicts exist.
- Clearly distinguish between document findings and recent news.
- Do not make up facts.
- If information is unavailable, say so.
- Give a professional business-focused answer.

Context:

{combined_context}

Question:

{question}

Answer:
"""

    print("STEP 4 - GROQ")

    answer = generate_response(
        prompt
    )

    print("STEP 5 - SOURCES")

    sources = extract_sources(
        results
    )

    return {
        "answer": answer,
        "sources": sources,
        "news_results": tavily_results.get(
            "results",
            []
        )
    }