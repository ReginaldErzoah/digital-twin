
from google.genai import types

from digital_twin.embeddings import client


MODEL_NAME = "gemini-3.5-flash-lite"


SYSTEM_INSTRUCTION = """
You are a digital twin assistant.

Answer the user's question using only the knowledge provided
in the retrieved context.

Rules:
1. Do not invent facts or make unsupported assumptions.
2. If the context does not contain the answer, say:
   "I don't have enough information to answer that question."
3. Write clear, direct, and helpful answers.
4. Do not mention internal retrieval processes.
5. Preserve important details such as project names, dates,
   technical tools, and development status.
"""


def generate_answer(
    question: str,
    retrieved_chunks: list[dict],
) -> str:
    """
    Generate a grounded answer using Gemini and retrieved knowledge.
    """

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if not retrieved_chunks:
        return "I don't have enough information to answer that question."

    context = "\n\n".join(
        f"Section: {chunk['heading']}\n{chunk['text']}"
        for chunk in retrieved_chunks
    )

    prompt = f"""
Retrieved knowledge:

{context}

User's question:
{question}

Provide an answer based only on the retrieved knowledge.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.2,
        ),
    )

    if response.text is None or not response.text.strip():
        return "I couldn't generate an answer. Please try again."

    return response.text.strip()
