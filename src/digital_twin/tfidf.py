import math


def calculate_tf(words):
    """
    Calculate term frequency for each word.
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


def calculate_tfidf(chunks):
    """
    Calculate TF-IDF scores for every word in every chunk.
    """

    idf_scores = calculate_idf(chunks)

    tfidf_vectors = []

    for chunk in chunks:
        words = chunk.split()

        tf_scores = calculate_tf(words)

        chunk_vector = {}

        for word, tf_score in tf_scores.items():
            idf_score = idf_scores[word]

            chunk_vector[word] = tf_score * idf_score

        tfidf_vectors.append(chunk_vector)

    return tfidf_vectors


def calculate_query_vector(query, idf_scores):
    """
    Convert a visitor's question into a TF-IDF vector
    using the knowledge base's existing IDF scores.
    """

    words = query.split()

    tf_scores = calculate_tf(words)

    query_vector = {}

    for word, tf_score in tf_scores.items():
        if word in idf_scores:
            query_vector[word] = tf_score * idf_scores[word]

    return query_vector