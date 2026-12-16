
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


MAX_RETRIEVAL_ATTEMPTS = 2
TOP_K = 5

FALLBACK_RESPONSE = (
    "I don't have enough information "
    "to answer that question."
)


def extract_conversation_topic(result):
    """
    Identify the most appropriate topic from a retrieved result.
    """

    heading = result.get("heading")
    parent_heading = result.get("parent_heading")

    if not heading:
        return None

    # Remove section numbering from the heading.
    clean_heading = re.sub(
        r"^\d+(?:\.\d+)*\s*",
        "",
        heading
    ).strip()

    if not clean_heading:
        return None

    if parent_heading:
        clean_parent = re.sub(
            r"^\d+(?:\.\d+)*\s*",
            "",
            parent_heading
        ).strip()

        heading_number = re.match(
            r"^(\d+(?:\.\d+)*)",
            heading
        )

        parent_number = re.match(
            r"^(\d+(?:\.\d+)*)",
            parent_heading
        )

        if heading_number and parent_number:

            heading_depth = len(
                heading_number.group(1).split(".")
            )

            parent_depth = len(
                parent_number.group(1).split(".")
            )

            # Use the parent only when it is a specific
            # topic above a deeper subsection.
            if (
                heading_depth >= 3
                and parent_depth >= 2
                and clean_parent
            ):
                return clean_parent

    return clean_heading


def build_retry_query(current_topic, intent):
    """
    Build a more focused query for a second retrieval attempt.
    """

    if not current_topic:
        return None

    if intent == "overview":
        return current_topic

    return f"{current_topic} {intent}"


def process_question(question, knowledge_index, conversation=None):
    """
    Coordinate the agent's decision-making, retrieval,
    evaluation, retry mechanism, and response generation.
    """

    # Step 1: Validate the question.
    if not isinstance(question, str):
        raise TypeError("Question must be a string.")

    question = question.strip()

    if not question:
        return "Please enter a question."

    # Step 2: Initialize conversation state.
    if conversation is None:
        conversation = create_conversation()

    add_message(
        conversation,
        "user",
        question
    )

    # Preserve the previous conversation topic.
    current_topic = conversation["current_topic"]

    # Step 3: Resolve follow-up references.
    resolved_question = resolve_follow_up(
        question,
        conversation
    )

    # Step 4: Decide what action to take.
    decision = select_action(resolved_question)

    if decision["action"] == "reject":

        response = FALLBACK_RESPONSE

        add_message(
            conversation,
            "assistant",
            response
        )

        return response

    # Step 5: Initialize retrieval state.
    attempt = 1
    evaluation = None
    next_decision = None

    # Step 6: Execute the retrieval and evaluation loop.
    while attempt <= MAX_RETRIEVAL_ATTEMPTS:

        if attempt == 1:
            retrieval_query = resolved_question

        else:
            retrieval_query = build_retry_query(
                current_topic,
                decision["intent"]
            )

            if not retrieval_query:
                break

        # Retrieve relevant knowledge chunks.
        results = retrieve_documents(
            retrieval_query,
            knowledge_index,
            top_k=TOP_K
        )

        # Evaluate retrieval quality.
        evaluation = evaluate_results(
            results,
            question=resolved_question
        )

        # Decide whether to respond, retry, or reject.
        next_decision = select_next_action(
            evaluation,
            attempt=attempt,
            max_attempts=MAX_RETRIEVAL_ATTEMPTS,
            has_topic=bool(current_topic)
        )

        if next_decision["action"] != "retry":
            break

        attempt += 1

    # Step 7: Generate the response if evaluation succeeded.
    if (
        evaluation is not None
        and next_decision is not None
        and next_decision["action"] == "respond"
    ):

        response = generate_response(
            resolved_question,
            evaluation["relevant_results"]
        )

        if not isinstance(response, str) or not response.strip():
            response = FALLBACK_RESPONSE

    else:
        response = FALLBACK_RESPONSE

    # Step 8: Update the conversation topic.
    if (
        evaluation is not None
        and next_decision is not None
        and next_decision["action"] == "respond"
        and response != FALLBACK_RESPONSE
        and evaluation["relevant_results"]
    ):

        new_topic = extract_conversation_topic(
            evaluation["relevant_results"][0]
        )

        if new_topic:
            set_current_topic(
                conversation,
                new_topic
            )

    # Step 9: Store the assistant's response.
    add_message(
        conversation,
        "assistant",
        response
    )

    return response
