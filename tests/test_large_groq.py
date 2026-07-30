# from services.groq_service import (
#     generate_response
# )

# prompt = open(
#     "current_prompt.txt",
#     encoding="utf-8"
# ).read()

# print(
#     "PROMPT LENGTH:",
#     len(prompt)
# )

# response = generate_response(
#     prompt
# )

# print(response)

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

prompt = open(
    "current_prompt.txt",
    encoding="utf-8"
).read()

print(
    "PROMPT LENGTH:",
    len(prompt)
)

response = generate_response(
    prompt
)

print("\nRESPONSE\n")

print(response)