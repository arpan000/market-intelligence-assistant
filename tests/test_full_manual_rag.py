import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from rag.retrieval.retriever import (
    retrieve_documents
)

from rag.generation.context_builder import (
    build_context
)

from services.groq_service import (
    generate_response
)

print("STEP 1 - RETRIEVAL")

results = retrieve_documents(
    "What are Tesla's key business priorities?"
)

print("STEP 2 - CONTEXT")

context = build_context(
    results
)

print(
    "CONTEXT LENGTH:",
    len(context)
)

print("STEP 3 - PROMPT")

prompt = f"""
You are a Market Intelligence Assistant.

Use ONLY the provided context.

Context:

{context}

Question:

What are Tesla's key business priorities?

Answer:
"""

print(
    "PROMPT LENGTH:",
    len(prompt)
)

print("STEP 4 - GROQ")

answer = generate_response(
    prompt
)

print("STEP 5 - ANSWER")

print("\nANSWER\n")

print(answer)