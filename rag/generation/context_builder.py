def build_context(results):

    documents = results.get(
        "documents",
        [[]]
    )[0]

    metadatas = results.get(
        "metadatas",
        [[]]
    )[0]

    context_parts = []

    for index, (
        document,
        metadata
    ) in enumerate(
        zip(
            documents,
            metadatas
        ),
        start=1
    ):

        source = metadata.get(
            "source",
            "Unknown Source"
        )

        context_parts.append(

            f"""
Source {index}: {source}

{document}
"""
        )

    separator = "\n" + ("-" * 80) + "\n"

    return separator.join(
        context_parts
    )