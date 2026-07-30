import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from services.tavily_service import (
    search_web
)

print(
    "SEARCHING..."
)

results = search_web(
    "Latest Tesla AI developments"
)

print(
    "\nRESULTS\n"
)

print(results)