from document_loaders.pdf_loader import load_pdf
from text_processing.text_cleaning import clean_text
from text_splitters.recursive_splitter import split_documents
from embeddings.embedding_model import get_embedding_model

from langchain_chroma import Chroma #type:ignore


# Configuration
PDF_PATH = "data/documents/hr_policy.pdf"
DB_PATH = "chroma_db"
COLLECTION_NAME = "hr_policy_collection"


def index_documents(rebuild=False):

    embedding_model = get_embedding_model()

    # Connect to existing ChromaDB
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=DB_PATH
    )

    # Check existing records
    existing_count = vector_store._collection.count()

    if existing_count > 0 and not rebuild:

        print("Existing vector database found!")
        print("Total chunks already stored:", existing_count)

        return vector_store

    # Rebuild only when explicitly requested
    if rebuild and existing_count > 0:

        vector_store.delete_collection()

        vector_store = Chroma(
            collection_name=COLLECTION_NAME,
            embedding_function=embedding_model,
            persist_directory=DB_PATH
        )

    # Load PDF
    documents = load_pdf(PDF_PATH)

    print("PDF loaded successfully!")
    print("Total pages:", len(documents))

    # Clean text while preserving metadata
    for doc in documents:
        doc.page_content = clean_text(doc.page_content)

    # Split into chunks
    chunks = split_documents(documents)

    print("Total chunks generated:", len(chunks))

    # Generate unique IDs
    ids = [f"hr_policy_chunk_{i}" for i in range(len(chunks))]

    # Store documents and embeddings
    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    print("\nIndexing completed successfully!")
    print("Total chunks stored:", vector_store._collection.count())

    return vector_store


if __name__ == "__main__":

    index_documents()
