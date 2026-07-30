def build_news_context(
    tavily_results
):

    news_context = ""

    results = tavily_results.get(
        "results",
        []
    )

    for idx, result in enumerate(
        results,
        start=1
    ):

        title = result.get(
            "title",
            ""
        )

        content = result.get(
            "content",
            ""
        )

        url = result.get(
            "url",
            ""
        )

        news_context += f"""
News Source {idx}

Title:
{title}

Content:
{content}

URL:
{url}

"""

    return news_context