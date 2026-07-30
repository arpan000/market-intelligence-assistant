from rag.vectorstore.chroma_manager import (
    get_collection
)

from rag.embeddings.local_embedding import (
    generate_embeddings_batch
)

from rag.vectorstore.chunk_selector import (
    select_representative_chunks
)


def ingest_chunks(
    chunks,
    batch_size=20
):

    collection = get_collection()
    selected_chunks = chunks

    # selected_chunks = (
    #     select_representative_chunks(
    #         chunks,
    #         # chunks_per_document=1
    #     )
    # )

    print(
        f"\nSelected Chunks: {len(selected_chunks)}"
    )

    stored_count = 0

    for start in range(
        0,
        len(selected_chunks),
        batch_size
    ):

        batch_chunks = selected_chunks[
            start:start + batch_size
        ]

        texts = [
            chunk["text"]
            for chunk in batch_chunks
        ]

        print(
            f"Processing batch of {len(texts)} chunks..."
        )

        embeddings = (
            generate_embeddings_batch(
                texts
            )
        )

        print(
            f"Embeddings received: {len(embeddings)}"
        )

        ids = []
        documents = []
        metadatas = []

        for chunk in batch_chunks:

            ids.append(
                f"{chunk['source']}_{chunk['chunk_id']}"
            )

            documents.append(
                chunk["text"]
            )

            metadatas.append(
                {
                    "source": chunk["source"],
                    "category": chunk["category"],
                    "company": chunk["company"],
                    "chunk_id": chunk["chunk_id"]
                }
            )

        print(
            "Adding to Chroma..."
        )

        collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

        stored_count += len(batch_chunks)

        print(
            f"Stored: {stored_count}"
        )

    return stored_count