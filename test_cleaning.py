from document_loaders.pdf_loader import load_pdf
from text_processing.text_cleaning import clean_text

pdf_path = "data/documents/hr_policy.pdf"

docs = load_pdf(pdf_path)

cleaned_text = clean_text(docs[0].page_content)

print("Original text length:", len(docs[0].page_content))
print("Cleaned text length:", len(cleaned_text))

print("\nCleaned text:\n")
print(cleaned_text)
