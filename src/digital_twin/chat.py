import gradio as gr

from digital_twin.agent import process_question
from digital_twin.conversation import create_conversation
from digital_twin.knowledge_index import build_knowledge_index


KNOWLEDGE_FILE = "data/knowledge.md"


def load_knowledge():
    """
    Build the knowledge index when the application starts.
    """

    return build_knowledge_index(KNOWLEDGE_FILE)


# Build the knowledge index once.
knowledge_index = load_knowledge()


def chat(message, history, conversation):
    """
    Process a user message and update the chat.
    """

    if conversation is None:
        conversation = create_conversation()

    response = process_question(
        message,
        knowledge_index,
        conversation
    )

    updated_history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": response}
    ]

    return "", updated_history, conversation


def create_app():
    """
    Create and configure the Gradio application.
    """

    with gr.Blocks(title="Reginald's Digital Twin") as app:

        gr.Markdown(
            """
            # Reginald's Digital Twin

            Ask questions about my professional background,
            technical skills, projects, and experience.
            """
        )

        chatbot = gr.Chatbot(
            label="Digital Twin"
        )

        conversation_state = gr.State(
            value=create_conversation
        )

        message = gr.Textbox(
            placeholder="Ask me something...",
            label="Your message"
        )

        message.submit(
            fn=chat,
            inputs=[
                message,
                chatbot,
                conversation_state
            ],
            outputs=[
                message,
                chatbot,
                conversation_state
            ]
        )

    return app
