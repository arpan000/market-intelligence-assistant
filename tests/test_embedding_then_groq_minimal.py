import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from rag.embeddings.local_embedding import (
    generate_embedding
)

from services.groq_service import (
    generate_response
)

print("STEP 1")

generate_embedding(
    "Tesla business priorities"
)

print("STEP 2")

answer = generate_response(
    "What is a stock market?"
)

print("STEP 3")

print(answer)