
import re

from digital_twin.retriever import retrieve_documents
from digital_twin.text_processor import preprocess_text

from digital_twin.conversation import (
    create_conversation,
    add_message,
    set_current_topic,
    resolve_follow_up
)


RELEVANCE_THRESHOLD = 0.25


def filter_follow_up_results(results, question, current_topic):
    """
    Check whether retrieved chunks contain terms
    relevant to the actual follow-up question.
    """

    # Extract meaningful question terms
    question_words = set(
        preprocess_text(question).split()
    )

    # Extract current topic terms
    topic_words = set(
        preprocess_text(current_topic).split()
    )

    # Remove topic terms to isolate the question focus
    focus_words = question_words - topic_words

    # If no question-specific terms remain, retain results
    if not focus_words:
        return results

    filtered_results = []

    for result in results:

        # Process the retrieved content
        content_words = set(
            preprocess_text(result["chunk"]).split()
        )

        # Require at least one question-specific term
        if focus_words.intersection(content_words):
            filtered_results.append(result)

    return filtered_results


def process_question(question, knowledge_index, conversation=None):
    """
    Process a user question using retrieval and conversation memory.
    """

    # Step 1: Validate the question
    if not isinstance(question, str):
        raise TypeError("Question must be a string.")

    if not question.strip():
        return "Please enter a question."

    # Step 2: Create conversation state if necessary
    if conversation is None:
        conversation = create_conversation()

    # Step 3: Store the original user question
    add_message(conversation, "user", question)

    # Preserve the topic before processing the question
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

    # Step 6: Filter results by retrieval relevance
    relevant_results = []

    for result in results:

        if result["score"] >= RELEVANCE_THRESHOLD:
            relevant_results.append(result)

    # Step 7: Apply the follow-up answerability check
    if previous_topic and resolved_question != question:

        relevant_results = filter_follow_up_results(
            relevant_results,
            resolved_question,
            previous_topic
        )

    # Step 8: Handle unsupported questions
    if not relevant_results:

        response = (
            "I don't have enough information "
            "to answer that question."
        )

        add_message(conversation, "assistant", response)

        return response

    # Step 9: Identify the current topic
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

    # Step 10: Construct the response
    response_parts = []

    for result in relevant_results:

        heading = result["heading"]
        parent_heading = result["parent_heading"]
        content = result["chunk"]

        if parent_heading:
            context = f"{parent_heading} > {heading}"
        else:
            context = heading

        response_parts.append(
            f"{context}\n{content}"
        )

    response = "\n\n".join(response_parts)

    # Step 11: Store the assistant response
    add_message(
        conversation,
        "assistant",
        response
    )

    return response
