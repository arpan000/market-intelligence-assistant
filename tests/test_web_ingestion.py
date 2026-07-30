import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from ingestion.process_web_url import (
    process_web_url
)

stored = process_web_url(
    "https://en.wikipedia.org/wiki/Artificial_intelligence"
)

print(
    "\nFINAL STORED:",
    stored
)