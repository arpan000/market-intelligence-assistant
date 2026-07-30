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
    "What are Tesla's key business priorities and latest AI developments?"
)

print("\nANSWER\n")

print(
    response["answer"]
)

print("\nDOCUMENT SOURCES\n")

for source in response["sources"]:

    print(source)

print("\nNEWS RESULTS FOUND:")

print(
    len(
        response["news_results"]
    )
)