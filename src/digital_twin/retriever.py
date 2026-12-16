
from digital_twin.text_processor import preprocess_text
from digital_twin.tfidf import calculate_query_vector
from digital_twin.similarity import calculate_cosine_similarity


def retrieve_documents(query, knowledge_index, top_k=3):
    """
    Retrieve the most relevant knowledge chunks for a question.

    Args:
        query (str): Visitor's question.
        knowledge_index (dict): Prepared knowledge index.
        top_k (int): Maximum number of results to return.

    Returns:
        list: Ranked chunks with similarity scores.
    """

    if not query.strip():
        return []

    chunks = knowledge_index["chunks"]
    vectors = knowledge_index["vectors"]
    idf_scores = knowledge_index["idf_scores"]

    if not chunks:
        return []

    # Preprocess the visitor's question
    processed_query = preprocess_text(query)

    # Calculate query vector using existing IDF scores
    query_vector = calculate_query_vector(
        processed_query,
        idf_scores
    )

    # Compare the query against stored chunk vectors
    results = []

    for index, chunk_vector in enumerate(vectors):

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

    # Return the top results
    return results[:top_k]