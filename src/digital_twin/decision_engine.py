from digital_twin.response_generator import identify_question_intent


def select_action(question):
    """
    Decide which action the agent should take
    based on the user's question.
    """

    intent = identify_question_intent(question)

    # Unsupported question
    if intent == "unsupported":
        return {
            "action": "reject",
            "intent": intent,
            "reason": "The question does not match a supported intent."
        }

    # General overview request
    if intent == "overview":
        return {
            "action": "retrieve_knowledge",
            "intent": intent,
            "reason": "The user requested general information."
        }

    # Specific information request
    if intent in {
        "objectives",
        "architecture",
        "status",
        "technologies"
    }:
        return {
            "action": "retrieve_knowledge",
            "intent": intent,
            "reason": f"The user requested {intent} information."
        }

    # Fallback
    return {
        "action": "reject",
        "intent": intent,
        "reason": "No suitable action was identified."
    }
