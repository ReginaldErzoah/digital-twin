import math

def calculate_tf(words):
    """
    Calculate term frequency for each word.

    Args:
        words (list): A list of words from a text chunk.

    Returns:
        dict: Each word and its term frequency.
    """

    word_count = len(words)

    if word_count == 0:
        return {}

    frequencies = {}

    for word in words:
        if word not in frequencies:
            frequencies[word] = 0

        frequencies[word] += 1

    tf_scores = {}

    for word, count in frequencies.items():
        tf_scores[word] = count / word_count

    return tf_scores


def calculate_idf(chunks):
    """
    Calculate inverse document frequency for all unique words.

    Args:
        chunks (list): A list of text chunks.

    Returns:
        dict: Each unique word and its IDF score.
    """

    total_chunks = len(chunks)

    if total_chunks == 0:
        return {}

    document_frequency = {}

    for chunk in chunks:
        words = set(chunk.split())

        for word in words:
            if word not in document_frequency:
                document_frequency[word] = 0

            document_frequency[word] += 1

    idf_scores = {}

    for word, frequency in document_frequency.items():
        idf_scores[word] = math.log(
            (total_chunks + 1) / (frequency + 1)
        ) + 1

    return idf_scores
