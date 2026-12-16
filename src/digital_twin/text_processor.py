
def preprocess_text(text):
    """
    Clean and standardize text for information retrieval.

    Args:
        text (str): Original document text.

    Returns:
        str: Cleaned and standardized text.
    """

    text = text.lower()

    words = text.split()

    cleaned_text = " ".join(words)

    return cleaned_text