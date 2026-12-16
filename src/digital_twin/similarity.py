import math


def calculate_dot_product(vector_a, vector_b):
    """
    Calculate the dot product of two TF-IDF vectors.
    """

    dot_product = 0

    for word in vector_a:
        if word in vector_b:
            dot_product += vector_a[word] * vector_b[word]

    return dot_product


def calculate_cosine_similarity(vector_a, vector_b):
    """
    Calculate cosine similarity between two TF-IDF vectors.
    """

    dot_product = calculate_dot_product(vector_a, vector_b)

    magnitude_a = math.sqrt(
        sum(value ** 2 for value in vector_a.values())
    )

    magnitude_b = math.sqrt(
        sum(value ** 2 for value in vector_b.values())
    )

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    similarity = dot_product / (magnitude_a * magnitude_b)

    return similarity