# import sys
# from pathlib import Path

# sys.path.append(
#     str(
#         Path(__file__).resolve().parent.parent
#     )
# )

# from rag.generation.rag_pipeline import (
#     ask_question
# )

# answer = ask_question(
#     "What are Tesla's key business priorities?"
# )

# print("\nRAG ANSWER\n")

# print(answer)

import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from rag.generation.rag_pipeline import (
    ask_question
)

response = ask_question(
    "What are Tesla's key business priorities?"
)

print("\nANSWER\n")

print(
    response["answer"]
)

print("\nSOURCES\n")

for source in response["sources"]:

    print(
        f"- {source}"
    )