import re


def create_conversation():
    """
    Create and return a new conversation state.
    """

    return {
        "history": [],
        "current_topic": None
    }


def add_message(conversation, role, content):
    """
    Add a message to the conversation history.
    """

    if role not in {"user", "assistant"}:
        raise ValueError("Role must be 'user' or 'assistant'.")

    if not isinstance(content, str):
        raise TypeError("Message content must be a string.")

    message = {
        "role": role,
        "content": content
    }

    conversation["history"].append(message)


def set_current_topic(conversation, topic):
    """
    Set or update the current conversation topic.
    """

    if topic is not None and not isinstance(topic, str):
        raise TypeError("Topic must be a string or None.")

    conversation["current_topic"] = topic


def resolve_follow_up(question, conversation):
    """
    Resolve references to the current topic in a follow-up question.
    """

    if not isinstance(question, str):
        raise TypeError("Question must be a string.")

    current_topic = conversation["current_topic"]

    if not current_topic:
        return question

    references = {
        r"\bit\b": current_topic,
        r"\bits\b": f"{current_topic}'s",
        r"\bthis project\b": current_topic,
        r"\bthat project\b": current_topic,
        r"\bthe project\b": current_topic
    }

    resolved_question = question

    for pattern, replacement in references.items():
        resolved_question = re.sub(
            pattern,
            replacement,
            resolved_question,
            flags=re.IGNORECASE
        )

    return resolved_question
