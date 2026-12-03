import re


def clean_text(text):
    """
    Clean extracted PDF text.
    """

    # Remove unnecessary extra spaces
    text = re.sub(r'[ \t]+', ' ', text)

    # Remove excessive blank lines
    text = re.sub(r'\n+', '\n', text)

    # Remove unwanted characters while preserving punctuation
    text = re.sub(r'[^\w\s.,;:!?()/%&\'"-]', '', text)

    return text.strip()
