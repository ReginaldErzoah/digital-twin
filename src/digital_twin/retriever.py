from digital_twin.text_processor import preprocess_text
from digital_twin.tfidf import calculate_query_vector
from digital_twin.similarity import calculate_cosine_similarity


def calculate_heading_score(query, heading):
    """
    Calculate how many meaningful query terms
    appear in a chunk's heading.
    """

    query_words = set(query.split())
    heading_words = set(preprocess_text(heading).split())

    if not query_words:
        return 0.0

    matching_words = query_words.intersection(heading_words)

    return len(matching_words) / len(query_words)


def retrieve_documents(query, knowledge_index, top_k=3):
    """
    Retrieve relevant knowledge chunks using
    content similarity and heading relevance.
    """

    if not query.strip():
        return []

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    chunks = knowledge_index["chunks"]
    vectors = knowledge_index["vectors"]
    idf_scores = knowledge_index["idf_scores"]

    if not chunks:
        return []

    if len(chunks) != len(vectors):
        raise ValueError(
            "The number of chunks and vectors must match."
        )

    # Step 1: Preprocess the question
    processed_query = preprocess_text(query)

    # Step 2: Generate the query vector
    query_vector = calculate_query_vector(
        processed_query,
        idf_scores
    )

    # Step 3: Compare the question against every chunk
    results = []

    for index, chunk in enumerate(chunks):

        content_score = calculate_cosine_similarity(
            query_vector,
            vectors[index]
        )

        heading_score = calculate_heading_score(
            processed_query,
            chunk["heading"]
        )

        # Combine content and heading relevance
        final_score = (
            0.85 * content_score
            + 0.15 * heading_score
        )

        # Ignore chunks with no relevance
        if final_score == 0:
            continue

        results.append({
            "heading": chunk["heading"],
            "parent_heading": chunk["parent_heading"],
            "chunk": chunk["content"],
            "content_score": content_score,
            "heading_score": heading_score,
            "score": final_score
        })

    # Step 4: Rank results by final score
    results.sort(
        key=lambda result: result["score"],
        reverse=True
    )

    return results[:top_k]