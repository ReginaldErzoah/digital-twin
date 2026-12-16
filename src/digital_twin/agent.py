
from digital_twin.retriever import retrieve_documents


RELEVANCE_THRESHOLD = 0.15


def process_question(question, knowledge_index):
    """
    Process a visitor's question using a rule-based controller.
    """

    # Step 1: Validate the question
    if not question.strip():
        return "Please enter a question."

    # Step 2: Retrieve relevant information
    results = retrieve_documents(
        question,
        knowledge_index,
        top_k=3
    )

    # Step 3: Check whether any results were retrieved
    if not results:
        return "I couldn't find relevant information."

    # Step 4: Evaluate the best retrieval score
    best_result = results[0]

    if best_result["score"] < RELEVANCE_THRESHOLD:
        return (
            "I don't have enough information to answer "
            "that question."
        )

    # Step 5: Collect relevant information
    relevant_chunks = []

    for result in results:
        if result["score"] >= RELEVANCE_THRESHOLD:
            relevant_chunks.append(result["chunk"])

    # Step 6: Return the retrieved information
    response = "\n\n".join(relevant_chunks)

    return response