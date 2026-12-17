import gradio as gr

from digital_twin.rag_pipeline import ask_question


def respond(message: str, history: list[dict]) -> str:
    """
    Process a visitor's message and return the RAG-generated answer.
    """

    if not message.strip():
        return "Please enter a question."

    try:
        return ask_question(message)
    except Exception:
        return (
            "Sorry, I couldn't process your question right now. "
            "Please try again."
        )


def create_app():
    """Create the Gradio chatbot interface."""

    chatbot = gr.ChatInterface(
        fn=respond,
        title="Digital Twin Assistant",
        description=(
            "Ask me about my professional background, "
            "skills, projects, education, and experience."
        ),
        examples=[
            "Tell me about Reginald.",
            "What is Asaase Sense?",
            "What technologies does Reginald work with?",
            "Tell me about the UDAQE project.",
        ],
    )

    return chatbot
