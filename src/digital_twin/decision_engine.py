
from digital_twin.text_processor import preprocess_text
from digital_twin.response_generator import identify_question_intent


RELEVANCE_THRESHOLD = 0.25
KEYWORD_THRESHOLD = 0.50


def select_action(question):
    """
    Decide which initial action the agent should take.
    """

    intent = identify_question_intent(question)

    if intent == "unsupported":
        return {
            "action": "reject",
            "intent": intent,
            "reason": "The question does not match a supported intent."
        }

    if intent == "overview":
        return {
            "action": "retrieve_knowledge",
            "intent": intent,
            "reason": "The user requested general information."
        }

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

    return {
        "action": "reject",
        "intent": intent,
        "reason": "No suitable action was identified."
    }


def calculate_keyword_match(question, result):
    """
    Calculate keyword overlap between a question
    and a retrieved knowledge chunk.
    """

    question_words = set(preprocess_text(question).split())

    content = (
        result["heading"] + " "
        + str(result.get("parent_heading") or "") + " "
        + result["chunk"]
    )

    content_words = set(preprocess_text(content).split())

    if not question_words:
        return 0.0

    matching_words = question_words.intersection(content_words)

    return len(matching_words) / len(question_words)



def check_intent_evidence(intent, result):
    """
    Check whether a retrieved chunk contains
    evidence relevant to the requested intent.
    """

    content = (
        result["heading"] + " "
        + str(result.get("parent_heading") or "") + " "
        + result["chunk"]
    ).lower()

    evidence_patterns = {
        "objectives": [
            "objectives include",
            "objectives",
            "goals",
            "purpose",
            "aims"
        ],

        "architecture": [
            "planned architecture",
            "architecture",
            "architectural design"
        ],

        "status": [
            "development status",
            "current status"
        ],

        "technologies": [
            "technologies used:",
            "technology stack:",
            "tech stack:",
            "built with",
            "built using",
            "implemented with",
            "implemented using",
            "tools and technologies:"
        ]
    }

    if intent == "overview":
        return True

    # For technology questions, accept relevant project
    # evidence even when no technology stack is documented.
    if intent == "technologies":
        return "asaase sense" in content

    patterns = evidence_patterns.get(intent, [])

    for pattern in patterns:
        if pattern in content:
            return True

    return False



def evaluate_results(
    results,
    question=None,
    relevance_threshold=RELEVANCE_THRESHOLD
):
    """
    Evaluate retrieved chunks using similarity,
    keyword overlap, and question intent.
    """

    relevant_results = []

    if not results:
        return {
            "sufficient": False,
            "relevant_results": [],
            "reason": "No knowledge chunks were retrieved."
        }

    intent = None

    if question is not None:
        intent = identify_question_intent(question)

    for result in results:

        # Check similarity score
        similarity_score = result["score"]

        if similarity_score < relevance_threshold:
            continue

        # Check keyword overlap
        if question is not None:

            keyword_score = calculate_keyword_match(
                question,
                result
            )

            if keyword_score < KEYWORD_THRESHOLD:
                continue

        else:
            keyword_score = None

        # Check question-specific evidence
        if intent is not None:

            intent_match = check_intent_evidence(
                intent,
                result
            )

            if not intent_match:
                continue

        else:
            intent_match = None

        # Keep the result if it passes evaluation
        evaluated_result = result.copy()

        evaluated_result["keyword_score"] = keyword_score
        evaluated_result["intent_match"] = intent_match

        relevant_results.append(evaluated_result)

    if relevant_results:
        return {
            "sufficient": True,
            "relevant_results": relevant_results,
            "reason": "Retrieved chunks passed evaluation."
        }

    return {
        "sufficient": False,
        "relevant_results": [],
        "reason": (
            "Retrieved chunks did not contain sufficient "
            "question-relevant evidence."
        )
    }


def select_next_action(
    evaluation,
    attempt=1,
    max_attempts=2,
    has_topic=False
):
    """
    Decide whether to respond, retry retrieval, or reject.
    """

    if evaluation["sufficient"]:
        return {
            "action": "respond",
            "reason": "The retrieved information passed evaluation."
        }

    if attempt < max_attempts and has_topic:
        return {
            "action": "retry",
            "reason": (
                "Retrieval was insufficient. "
                "Trying a topic-focused search."
            )
        }

    return {
        "action": "reject",
        "reason": "The retrieved information was insufficient."
    }
