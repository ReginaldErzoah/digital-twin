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



def evaluate_results(results, relevance_threshold=0.25):
    """
    Evaluate whether retrieved knowledge is sufficiently relevant.
    """

    relevant_results = []

    for result in results:

        if result["score"] >= relevance_threshold:
            relevant_results.append(result)

    if relevant_results:
        return {
            "sufficient": True,
            "relevant_results": relevant_results,
            "reason": "Relevant knowledge was retrieved."
        }

    return {
        "sufficient": False,
        "relevant_results": [],
        "reason": "No sufficiently relevant knowledge was retrieved."
    }


def select_next_action(evaluation):
    """
    Decide what the agent should do after evaluating retrieval.
    """

    if evaluation["sufficient"]:
        return {
            "action": "respond",
            "reason": "The retrieved information passed evaluation."
        }

    return {
        "action": "reject",
        "reason": "The retrieved information was insufficient."
    }
