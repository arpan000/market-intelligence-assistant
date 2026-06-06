from ingestion.loaders.document_loader import load_documents
from ingestion.cleaners.text_cleaner import clean_text
from rag.chunking.text_chunker import chunk_text
from rag.chunking.chunk_metadata import create_chunk_metadata


def process_documents(folder_path):

    documents = load_documents(folder_path)

    processed_docs = []

    for doc in documents:

        cleaned_text = clean_text(doc["text"])

        chunks = chunk_text(cleaned_text)

        metadata_chunks = create_chunk_metadata(
        doc["path"],
        chunks
    )

        processed_docs.extend(metadata_chunks)

    return processed_docs