import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from ingestion.processors.document_processor import (
    process_documents
)

chunks = process_documents(
    "uploads"
)

text = chunks[0]["text"]

print(
    f"Length: {len(text)}"
)

for i, ch in enumerate(text):

    if ord(ch) > 127:

        print(
            f"Non-ASCII at position {i}: {repr(ch)} ord={ord(ch)}"
        )