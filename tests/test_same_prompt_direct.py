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

results = retrieve_documents(
    "What are Tesla's key business priorities?"
)

context = build_context(
    results
)

prompt = f"""
Context:

{context}

Question:

What are Tesla's key business priorities?

Answer:
"""

print(
    "PROMPT READY"
)
with open(
    "current_prompt.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write(prompt)

print(
    "PROMPT SAVED"
)

print(
    len(prompt)
)
response = generate_response(
    prompt
)

print(
    response
)