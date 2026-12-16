
from digital_twin.text_processor import preprocess_text
from digital_twin.tfidf import calculate_tfidf
from digital_twin.similarity import calculate_cosine_similarity


def retrieve_documents(query, chunks, top_k=3):
    """
    Retrieve the most relevant chunks for a visitor's question.

    Args:
        query (str): Visitor's question.
        chunks (list): List of knowledge chunks.
        top_k (int): Maximum number of results to return.

    Returns:
        list: Ranked chunks with their similarity scores.
    """

    if not query.strip() or not chunks:
        return []

    # Preprocess the visitor's question
    processed_query = preprocess_text(query)

    # Represent the question as a TF-IDF vector
    query_vector = calculate_tfidf(
        [processed_query]
    )[0]

    # Calculate TF-IDF vectors for all knowledge chunks
    chunk_vectors = calculate_tfidf(chunks)

    # Compare the query against every knowledge chunk
    results = []

    for index, chunk_vector in enumerate(chunk_vectors):

        similarity = calculate_cosine_similarity(
            query_vector,
            chunk_vector
        )

        results.append({
            "chunk": chunks[index],
            "score": similarity
        })

    # Rank results from highest to lowest similarity
    results.sort(
        key=lambda result: result["score"],
        reverse=True
    )

    # Return only the top results
    return results[:top_k]
