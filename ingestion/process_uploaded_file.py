from ingestion.loaders.document_loader import (
    load_document
)

from rag.chunking.text_chunker import (
    chunk_text
)

from rag.vectorstore.ingestion_pipeline import (
    ingest_chunks
)


def process_uploaded_file(
    file_path,
    company="Unknown",
    category="uploaded"
):

    print("LOADING DOCUMENT...")

    text = load_document(
        file_path
    )

    print("CHUNKING DOCUMENT...")

    chunks = chunk_text(
        text
    )

    prepared_chunks = []

    source = file_path.split("\\")[-1]

    for idx, chunk in enumerate(chunks):

        prepared_chunks.append(
            {
                "text": chunk,
                "source": source,
                "company": company,
                "category": category,
                "chunk_id": idx
            }
        )

    print(
        f"TOTAL CHUNKS: {len(prepared_chunks)}"
    )

    stored = ingest_chunks(
        prepared_chunks
    )

    print(
        f"STORED CHUNKS: {stored}"
    )

    return stored