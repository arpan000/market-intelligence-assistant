# import sys
# from pathlib import Path

# sys.path.append(
#     str(
#         Path(__file__).resolve().parent.parent
#     )
# )

# from rag.vectorstore.chroma_manager import (
#     get_collection
# )

# import requests


# collection = get_collection()

# print(
#     "COLLECTION LOADED"
# )

# results = collection.get()

# print(
#     "COLLECTION READ"
# )

# response = requests.get(
#     "https://httpbin.org/get"
# )

# print(
#     "REQUEST COMPLETE"
# )

# print(
#     response.status_code
# )

# import sys
# from pathlib import Path

# sys.path.append(
#     str(
#         Path(__file__).resolve().parent.parent
#     )
# )

# from rag.vectorstore.chroma_manager import (
#     get_collection
# )

# import requests

# print("STEP 1")

# collection = get_collection()

# print("STEP 2")

# response = requests.get(
#     "https://httpbin.org/get",
#     timeout=30
# )

# print("STEP 3")

# print(
#     response.status_code
# )

import sys
from pathlib import Path

sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from rag.retrieval.retriever import (
    retrieve_documents
)

import requests

try:

    print("STEP 1")

    results = retrieve_documents(
        "Tesla AI"
    )

    print("RETRIEVAL DONE")

    print(
        results.keys()
    )

    print("STEP 2")

    response = requests.get(
        "https://httpbin.org/get",
        timeout=30
    )

    print("STEP 3")

    print(
        response.status_code
    )

except Exception as e:

    print(
        "ERROR:",
        repr(e)
    )