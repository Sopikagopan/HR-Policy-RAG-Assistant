from langchain_community.document_loaders import PyPDFLoader #type:ignore


def load_pdf(file_path):
    """
    Load and extract text from an HR policy PDF.
    """
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    return documents


if __name__ == "__main__":

    pdf_path = "data/documents/hr_policy.pdf"

    docs = load_pdf(pdf_path)

    print("PDF loaded successfully!")
    print("Total pages:", len(docs))

    print("\nFirst page content:\n")
    print(docs[0].page_content)
