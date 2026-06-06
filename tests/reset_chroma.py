# import sys
# from pathlib import Path

# sys.path.append(
#     str(Path(__file__).resolve().parent.parent)
# )

# import chromadb

# client = chromadb.PersistentClient(
#     path="vector_db"
# )

# client.delete_collection(
#     "market_intelligence"
# )

# print(
#     "Collection Deleted"
# )

import chromadb

client = chromadb.PersistentClient(
    path="vector_db"
)

try:

    client.delete_collection(
        "market_intelligence"
    )

    print(
        "Collection Deleted"
    )

except Exception:

    print(
        "Collection Not Found"
    )