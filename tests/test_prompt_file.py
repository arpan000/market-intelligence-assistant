import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from services.groq_service import (
    generate_response
)

with open(
    "debug_prompt.txt",
    "r",
    encoding="utf-8"
) as f:

    prompt = f.read()

print(
    "PROMPT LOADED"
)

print(
    len(prompt)
)

response = generate_response(
    prompt
)

print(response)