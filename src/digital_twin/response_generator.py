import re


def identify_question_intent(question):
    """
    Identify the type of information requested by the user.
    """

    question = question.lower()

    intent_keywords = {
        "objectives": [
            "objective",
            "objectives",
            "goal",
            "goals",
            "purpose",
            "aim",
            "aims"
        ],
        "architecture": [
            "architecture",
            "architectural design",
            "design",
            "workflow",
            "structure"
        ],
        "status": [
            "development status",
            "current status",
            "status",
            "progress"
        ],
        "technologies": [
            "technologies",
            "technology",
            "tech stack",
            "tools",
            "libraries",
            "frameworks"
        ]
    }

    for intent, keywords in intent_keywords.items():

        for keyword in keywords:

            if keyword in question:
                return intent

    return "overview"


def extract_objectives(results):
    """
    Extract the objectives section from retrieved chunks.
    """

    for result in results:

        content = result["chunk"]

        match = re.search(
            r"Its objectives include:\s*(.*?)(?=\n\s*\n|\Z)",
            content,
            flags=re.IGNORECASE | re.DOTALL
        )

        if match:
            return "Objectives:\n\n" + match.group(1).strip()

    return None


def extract_architecture(results):
    """
    Extract the planned architecture from retrieved chunks.
    """

    for result in results:

        content = result["chunk"]

        match = re.search(
            r"\*\*Planned architecture:\*\*\s*(.*?```.*?```)",
            content,
            flags=re.IGNORECASE | re.DOTALL
        )

        if match:
            return "Planned architecture:\n\n" + match.group(1).strip()

    return None


def extract_status(results):
    """
    Extract the development status from retrieved chunks.
    """

    for result in results:

        content = result["chunk"]

        match = re.search(
            r"\*\*Development status:\*\*\s*(.+)",
            content,
            flags=re.IGNORECASE
        )

        if match:
            return "Development status: " + match.group(1).strip()

    return None


def generate_response(question, results):
    """
    Generate a question-focused response from retrieved knowledge.
    """

    intent = identify_question_intent(question)

    if intent == "objectives":
        response = extract_objectives(results)

    elif intent == "architecture":
        response = extract_architecture(results)

    elif intent == "status":
        response = extract_status(results)

    elif intent == "technologies":
        response = None

    else:
        response_parts = []

        for result in results:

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

    if not response:
        return (
            "I don't have enough specific information "
            "to answer that question."
        )

    return response
