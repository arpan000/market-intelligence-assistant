from services.tavily_service import (
    search_web
)


def get_market_news(query):

    results = search_web(
        query
    )

    return results.get(
        "results",
        []
    )