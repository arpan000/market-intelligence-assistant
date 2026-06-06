import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from rag.embeddings.gemini_embedding import (
    generate_embedding
)

text = """
Global EV Outlook 2025 Expanding sales in diverse markets
The IEA examines the full spectrum of energy issues including oil,
gas and coal supply and demand, renewable energy technologies,
electricity markets, energy efficiency, access to energy,
demand side management and much more.

Through its work, the IEA advocates policies that will enhance
the reliability, affordability and sustainability of energy
in its 32 Member countries, 13 Association countries and beyond.
"""

print(
    f"Length: {len(text)}"
)

embedding = generate_embedding(
    text
)

print(
    f"Embedding Length: {len(embedding)}"
)