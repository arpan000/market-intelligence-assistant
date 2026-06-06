import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from rag.vectorstore.chroma_manager import get_collection

collection = get_collection()

print(
    f"Total Records: {collection.count()}"
)