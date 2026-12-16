import re

from digital_twin.retriever import retrieve_documents
from digital_twin.conversation import (
    create_conversation,
    add_message,
    set_current_topic,
    resolve_follow_up
)
from digital_twin.response_generator import generate_response


RELEVANCE_THRESHOLD = 0.25


def process_question(question, knowledge_index, conversation=None):
    """
    Coordinate conversation management, knowledge retrieval,
    and question-focused response generation.
    """

    # Step 1: Validate the question
    if not isinstance(question, str):
        raise TypeError("Question must be a string.")

    if not question.strip():
        return "Please enter a question."

    # Step 2: Create conversation state if necessary
    if conversation is None:
        conversation = create_conversation()

    # Step 3: Store the original question
    add_message(
        conversation,
        "user",
        question
    )

    # Preserve the previous topic
    previous_topic = conversation["current_topic"]

    # Step 4: Resolve follow-up references
    resolved_question = resolve_follow_up(
        question,
        conversation
    )

    # Step 5: Retrieve relevant knowledge
    results = retrieve_documents(
        resolved_question,
        knowledge_index,
        top_k=5
    )

    # Step 6: Filter results by relevance
    relevant_results = []

    for result in results:

        if result["score"] >= RELEVANCE_THRESHOLD:
            relevant_results.append(result)

    # Step 7: Handle questions without relevant results
    if not relevant_results:

        response = (
            "I don't have enough information "
            "to answer that question."
        )

        add_message(
            conversation,
            "assistant",
            response
        )

        return response

    # Step 8: Generate a question-focused response
    response = generate_response(
        question,
        relevant_results
    )

    # Step 9: Update the current topic
    # Only update it when a meaningful answer was generated.
    if not response.startswith("I don't have enough"):

        current_topic = relevant_results[0]["heading"]

        # Remove section numbering
        current_topic = re.sub(
            r"^\d+(?:\.\d+)*\s*",
            "",
            current_topic
        ).strip()

        set_current_topic(
            conversation,
            current_topic
        )

    # Step 10: Store the assistant response
    add_message(
        conversation,
        "assistant",
        response
    )

    return response
