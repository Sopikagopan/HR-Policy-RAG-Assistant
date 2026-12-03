from langchain_text_splitters import RecursiveCharacterTextSplitter #type:ignore


def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":

    from document_loaders.pdf_loader import load_pdf
    from text_processing.text_cleaning import clean_text

    pdf_path = "data/documents/hr_policy.pdf"

    docs = load_pdf(pdf_path)

    # Clean each page while preserving its metadata
    for doc in docs:
        doc.page_content = clean_text(doc.page_content)

    chunks = split_documents(docs)

    print("Total chunks generated:", len(chunks))

    print("\nFirst chunk:\n")
    print(chunks[0].page_content)

    print("\nFirst chunk metadata:")
    print(chunks[0].metadata)
