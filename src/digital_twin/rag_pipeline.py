from digital_twin.generator import generate_answer
from digital_twin.retriever import retrieve_relevant_chunks
from digital_twin.vector_store import create_vector_store


def ask_question(
    question: str,
    top_k: int = 5,
) -> str:
    """
    Answer a question using retrieval-augmented generation.

    Args:
        question: Visitor's question.
        top_k: Maximum number of knowledge chunks to retrieve.

    Returns:
        A generated answer grounded in the knowledge base.
    """

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    # Connect to the existing ChromaDB collection.
    _, collection = create_vector_store()

    # Retrieve relevant knowledge.
    retrieved_chunks = retrieve_relevant_chunks(
        question,
        collection,
        top_k=top_k,
    )

    # Generate an answer using the retrieved knowledge.
    answer = generate_answer(
        question,
        retrieved_chunks,
    )

    return answer
