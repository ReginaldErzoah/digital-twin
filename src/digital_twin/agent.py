import re

from digital_twin.decision_engine import (
    select_action,
    evaluate_results,
    select_next_action
)

from digital_twin.retriever import retrieve_documents

from digital_twin.conversation import (
    create_conversation,
    add_message,
    set_current_topic,
    resolve_follow_up
)

from digital_twin.response_generator import generate_response


def process_question(question, knowledge_index, conversation=None):
    """
    Coordinate the agent's decision-making,
    retrieval, evaluation, and response generation.
    """

    # Step 1: Validate the question
    if not isinstance(question, str):
        raise TypeError("Question must be a string.")

    if not question.strip():
        return "Please enter a question."

    # Step 2: Initialize conversation state
    if conversation is None:
        conversation = create_conversation()

    add_message(conversation, "user", question)

    # Step 3: Select the initial action
    decision = select_action(question)

    # Step 4: Handle unsupported questions
    if decision["action"] == "reject":

        response = (
            "I don't have enough information "
            "to answer that question."
        )

        add_message(conversation, "assistant", response)

        return response

    # Step 5: Resolve follow-up references
    resolved_question = resolve_follow_up(
        question,
        conversation
    )

    # Step 6: Execute the selected action
    if decision["action"] == "retrieve_knowledge":

        results = retrieve_documents(
            resolved_question,
            knowledge_index,
            top_k=5
        )

    else:
        results = []

    # Step 7: Evaluate the retrieval results
    evaluation = evaluate_results(results)

    # Step 8: Select the next action
    next_decision = select_next_action(evaluation)

    # Step 9: Execute the next action
    if next_decision["action"] == "respond":

        response = generate_response(
            question,
            evaluation["relevant_results"]
        )

        # Do not return unsupported or empty answers
        if not response:
            response = (
                "I don't have enough information "
                "to answer that question."
            )

    else:

        response = (
            "I don't have enough information "
            "to answer that question."
        )

    # Step 10: Update the conversation topic
    if (
        next_decision["action"] == "respond"
        and response != (
            "I don't have enough information "
            "to answer that question."
        )
    ):

        current_topic = evaluation["relevant_results"][0]["heading"]

        current_topic = re.sub(
            r"^\d+(?:\.\d+)*\s*",
            "",
            current_topic
        ).strip()

        set_current_topic(
            conversation,
            current_topic
        )

    # Step 11: Store the assistant response
    add_message(
        conversation,
        "assistant",
        response
    )

    return response
