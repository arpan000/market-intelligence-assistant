import re


def clean_text(text):
    """
    Basic text cleaning
    """

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # Remove repeated newlines
    text = re.sub(r"\n+", "\n", text)

    # Remove leading/trailing spaces
    text = text.strip()

    return text