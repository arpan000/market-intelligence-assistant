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

generate_embedding(
    "Tesla business strategy"
)

print(
    "EMBEDDING COMPLETE"
)

response = generate_response(
    "What is a stock market?"
)

print(response)