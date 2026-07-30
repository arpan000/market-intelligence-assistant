from collections import defaultdict


def select_representative_chunks(
    chunks,
    chunks_per_document=None
):

    grouped_chunks = defaultdict(list)

    for chunk in chunks:

        source = chunk["source"]

        grouped_chunks[source].append(
            chunk
        )

    selected_chunks = []

    # for source, document_chunks in grouped_chunks.items():

    #     selected_chunks.extend(
    #         document_chunks[:chunks_per_document]
    #     )
    for source, document_chunks in grouped_chunks.items():

        if chunks_per_document is None:

            selected_chunks.extend(
                document_chunks
            )

        else:

            selected_chunks.extend(
                document_chunks[:chunks_per_document]
            )
    return selected_chunks