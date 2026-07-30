# from tavily import TavilyClient

# from config.settings import (
#     TAVILY_API_KEY
# )


# def search_web(
#     query,
#     max_results=5
# ):

#     client = TavilyClient(
#         api_key=TAVILY_API_KEY
#     )

#     response = client.search(
#         query=query,
#         max_results=max_results
#     )

#     return response


import requests

from config.settings import (
    TAVILY_API_KEY
)


def search_web(
    query,
    max_results=5
):

    headers = {
        "Content-Type":
        "application/json"
    }

    payload = {
        "api_key":
        TAVILY_API_KEY,

        "query":
        query,

        "max_results":
        max_results
    }

    response = requests.post(
        "https://api.tavily.com/search",
        json=payload,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    return response.json()