import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from ingestion.loaders.web_loader import (
    load_webpage
)

# text = load_webpage(
#     "https://www.microsoft.com/en-us/ai"
# )
text = load_webpage(
    "https://en.wikipedia.org/wiki/Artificial_intelligence"
)
print(
    "TEXT LENGTH:",
    len(text)
)

print("\nFIRST 1000 CHARACTERS:\n")

print(
    text[:1000]
)