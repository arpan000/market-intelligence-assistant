def extract_sources(results):

    metadatas = results.get(
        "metadatas",
        [[]]
    )[0]

    unique_sources = []

    seen = set()

    for metadata in metadatas:

        source = metadata.get(
            "source",
            "Unknown Source"
        )

        if source not in seen:

            seen.add(source)

            unique_sources.append(
                source
            )

    return unique_sources