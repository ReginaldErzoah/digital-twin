
def load_document(file_path):
    """
    Load a text document and return its contents.

    Args:
        file_path (str): Path to the document.

    Returns:
        str: The complete contents of the document.
    """

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    return content
