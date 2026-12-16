
def chunk_text(text, chunk_size=100):
    """
    Divide text into smaller chunks based on word count.

    Args:
        text (str): Text to divide.
        chunk_size (int): Maximum number of words per chunk.

    Returns:
        list: A list of text chunks.
    """

    words = text.split()

    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = words[i:i + chunk_size]

        chunks.append(" ".join(chunk))

    return chunks
