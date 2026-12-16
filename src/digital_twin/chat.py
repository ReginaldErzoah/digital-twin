import gradio as gr

from digital_twin.agent import process_question
from digital_twin.conversation import create_conversation
from digital_twin.knowledge_index import build_knowledge_index


KNOWLEDGE_FILE = "data/knowledge.md"


# Build the knowledge index once when the application starts.
knowledge_index = build_knowledge_index(KNOWLEDGE_FILE)


def respond(message, history, conversation):
    """
    Process a user's message and return the agent's response.
    """

    if conversation is None:
        conversation = create_conversation()

    response = process_question(
        message,
        knowledge_index,
        conversation
    )

    return response, conversation


def chat(message, history, request: gr.Request):
    """
    Gradio chat callback.
    """
    ...
