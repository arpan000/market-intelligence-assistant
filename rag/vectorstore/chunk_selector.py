from collections import defaultdict


def select_representative_chunks(
    chunks,
    chunks_per_document=1
):

    grouped_chunks = defaultdict(list)

    for chunk in chunks:

        source = chunk["source"]

        grouped_chunks[source].append(
            chunk
        )

    selected_chunks = []

    for source, document_chunks in grouped_chunks.items():

        selected_chunks.extend(
            document_chunks[:chunks_per_document]
        )

    return selected_chunks