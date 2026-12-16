
import re


def identify_question_intent(question):
    """
    Identify the type of information requested by the user.
    """

    question = question.lower().strip()

    intent_keywords = {
        "objectives": [
            "objective", "objectives",
            "goal", "goals", "purpose",
            "aim", "aims"
        ],
        "architecture": [
            "architecture", "architectural design",
            "design", "workflow", "structure"
        ],
        "status": [
            "development status", "current status",
            "status", "progress"
        ],
        "technologies": [
            "technologies", "technology",
            "tech stack", "tools",
            "libraries", "frameworks"
        ]
    }

    # Check for recognised question intents
    for intent, keywords in intent_keywords.items():

        for keyword in keywords:

            if keyword in question:
                return intent

    # Recognise general overview questions
    overview_patterns = [
        r"\btell me about\b",
        r"\bdescribe\b",
        r"\bgive me an overview\b",
        r"\bwhat is\b.*\boverview\b",
        r"\bexplain\b"
    ]

    for pattern in overview_patterns:

        if re.search(pattern, question):
            return "overview"

    # Do not assume unknown questions are overview questions
    return "unsupported"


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




def extract_technologies(results):
    """
    Extract technologies explicitly associated with a project.

    Do not confuse general technical skills with
    project-specific technology information.
    """

    technology_patterns = [
        r"\*\*technologies used:\*\*\s*(.*?)(?=\n\s*\n|\Z)",
        r"\*\*technology stack:\*\*\s*(.*?)(?=\n\s*\n|\Z)",
        r"\*\*tech stack:\*\*\s*(.*?)(?=\n\s*\n|\Z)"
    ]

    for result in results:

        content = result["chunk"]

        for pattern in technology_patterns:

            match = re.search(
                pattern,
                content,
                flags=re.IGNORECASE | re.DOTALL
            )

            if match:
                return (
                    "Technologies documented for this project:\n\n"
                    + match.group(1).strip()
                )

    return (
        "I don't have a confirmed project-specific "
        "technology stack documented yet. "
        "I can distinguish this from the general "
        "technical skills listed in my knowledge base."
    )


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
        response = extract_technologies(results)

    elif intent == "overview":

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

    else:
        # Reject questions that do not match a supported intent
        response = None

    if not response:
        return (
            "I don't have enough information "
            "to answer that question."
        )

    return response
