from ingestion.loaders.web_loader import (
    load_webpage
)

from rag.chunking.text_chunker import (
    chunk_text
)

from rag.vectorstore.ingestion_pipeline import (
    ingest_chunks
)


def process_web_url(url):

    print("DOWNLOADING WEBPAGE...")

    text = load_webpage(
        url
    )
    

    print("WEBPAGE DOWNLOADED")

    print(
        "TEXT LENGTH:",
        len(text)
    )

    print("CHUNKING WEBPAGE...")

    chunks = chunk_text(
        text
    )

    print(
        "TOTAL CHUNKS:",
        len(chunks)
    )

    prepared_chunks = []

    for idx, chunk in enumerate(chunks):

        prepared_chunks.append(
            {
                "text": chunk,
                "source": url,
                "company": "web",
                "category": "web_article",
                "chunk_id": idx
            }
        )

    stored = ingest_chunks(
        prepared_chunks
    )

    print(
        f"STORED CHUNKS: {stored}"
    )

    return stored