import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from services.gemini_service import (
    generate_response
)

response = generate_response(
    "Explain what a stock market is in 3 lines."
)

print("\nGemini Response:\n")

print(response)