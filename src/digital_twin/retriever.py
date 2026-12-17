from digital_twin.embeddings import embed_query


def retrieve_relevant_chunks(
    query: str,
    collection,
    top_k: int = 5,
) -> list[dict]:
    """
    Retrieve the most relevant knowledge chunks for a question.

    Args:
        query: Visitor's question.
        collection: ChromaDB collection.
        top_k: Maximum number of chunks to retrieve.

    Returns:
        A list of matching chunks with their metadata and similarity scores.
    """

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    # Convert the visitor's question into an embedding.
    query_embedding = embed_query(query)

    # Search ChromaDB using semantic similarity.
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )

    documents = results["documents"]
    metadatas = results["metadatas"]
    distances = results["distances"]

    if (
        not documents
        or documents[0] is None
        or not metadatas
        or metadatas[0] is None
        or not distances
        or distances[0] is None
    ):
        return []

    retrieved_chunks = []

    for document, metadata, distance in zip(
        documents[0],
        metadatas[0],
        distances[0],
    ):
        if document is None:
            continue

        metadata = metadata or {}

        retrieved_chunks.append(
            {
                "text": document,
                "heading": metadata.get("heading", "Unknown"),
                "chunk_index": metadata.get("chunk_index"),
                "distance": distance,
                "similarity": 1 - distance,
            }
        )

    return retrieved_chunks
