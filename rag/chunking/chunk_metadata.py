from rag.chunking.metadata_utils import extract_metadata


def create_chunk_metadata(path, chunks):

    base_metadata = extract_metadata(path)

    metadata_chunks = []

    for idx, chunk in enumerate(chunks):

        metadata_chunks.append(
            {
                "source": base_metadata["source"],
                "category": base_metadata["category"],
                "company": base_metadata["company"],
                "chunk_id": idx + 1,
                "text": chunk
            }
        )

    return metadata_chunks