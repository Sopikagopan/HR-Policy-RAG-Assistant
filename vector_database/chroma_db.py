from langchain_chroma import Chroma #type:ignore

from embeddings.embedding_model import get_embedding_model
from text_splitters.recursive_splitter import split_documents
from document_loaders.pdf_loader import load_pdf
from text_processing.text_cleaning import clean_text


def create_vector_database():

    # Load PDF
    pdf_path = "data/documents/hr_policy.pdf"
    documents = load_pdf(pdf_path)

    # Clean document text
    for doc in documents:
        doc.page_content = clean_text(doc.page_content)

    # Split into chunks
    chunks = split_documents(documents)

    # Load embedding model
    embedding_model = get_embedding_model()

    # Create ChromaDB
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        collection_name="hr_policy_collection",
        persist_directory="chroma_db"
    )

    print("Vector database created successfully!")
    print("Total chunks stored:", len(chunks))

    return vector_store


if __name__ == "__main__":

    create_vector_database()
