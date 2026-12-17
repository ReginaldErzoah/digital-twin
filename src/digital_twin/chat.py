
import gradio as gr
from google.genai.errors import APIError

from digital_twin.rag_pipeline import ask_question


def respond(message: str, history: list[dict]):
    """Process a question and return the user's message and AI response."""

    if not message.strip():
        return "", history

    try:
        answer = ask_question(message)

    except APIError:
        answer = (
            "The AI service is temporarily unavailable. "
            "Please try again shortly."
        )

    updated_history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": answer},
    ]

    return "", updated_history


APP_CSS = """
/* Main application */
body,
.gradio-container {
    background: #212121 !important;
    color: #eeeeee !important;
    font-family: Arial, Helvetica, sans-serif !important;
}

.gradio-container {
    max-width: 100% !important;
    min-height: 100vh !important;
    padding: 25px 5% !important;
}

footer {
    display: none !important;
}

/* Header */
#app-title {
    text-align: left !important;
    margin: 0 0 5px 0 !important;
}

#app-title h1 {
    color: #ffffff !important;
    font-size: 26px !important;
    font-weight: 600 !important;
    text-align: left !important;
}

#app-description {
    color: #a8a8a8 !important;
    text-align: left !important;
    margin-bottom: 20px !important;
}

/* Chat area */
#chatbot {
    background: #212121 !important;
    border: none !important;
    box-shadow: none !important;
    border-radius: 16px !important;
}

/* General message styling */
#chatbot .message {
    font-size: 15px !important;
    line-height: 1.7 !important;
}

/* User bubble */
#chatbot .message.user {
    background: #d9efff !important;
    color: #000000 !important;
    border: none !important;
    border-radius: 18px !important;
    padding: 12px 17px !important;
    box-shadow: none !important;
}

#chatbot .message.user * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Assistant bubble */
#chatbot .message.bot {
    background: #303030 !important;
    color: #f5f5f5 !important;
    border: none !important;
    border-radius: 18px !important;
    padding: 14px 18px !important;
    box-shadow: none !important;
}

/* Input area */
#message-box textarea {
    background: #303030 !important;
    color: #ffffff !important;
    border: 1px solid #505050 !important;
    border-radius: 16px !important;
    padding: 15px !important;
    font-size: 15px !important;
    box-shadow: none !important;
}

#message-box textarea::placeholder {
    color: #a5a5a5 !important;
}

/* Send button */
#send-button {
    background: #ffffff !important;
    color: #171717 !important;
    border: none !important;
    border-radius: 50% !important;
    width: 52px !important;
    min-width: 52px !important;
    height: 52px !important;
    font-size: 23px !important;
    font-weight: 600 !important;
    padding: 0 !important;
}

#send-button:hover {
    background: #d9efff !important;
}

/* Input row */
#input-row {
    align-items: center !important;
    gap: 12px !important;
}

/* Hide avatars */
#chatbot .avatar-container {
    display: none !important;
}
"""


with gr.Blocks(
    css=APP_CSS,
    title="Reginald 2.0",
) as demo:

    gr.Markdown(
        "# Reginald 2.0",
        elem_id="app-title",
    )

    gr.Markdown(
        "Personal AI Assistant",
        elem_id="app-description",
    )

    chatbot = gr.Chatbot(
        elem_id="chatbot",
        height=620,
        show_label=False,
        buttons=[],
        layout="bubble",
    )

    with gr.Row(elem_id="input-row"):
        message_box = gr.Textbox(
            placeholder="Message Reginald 2.0...",
            show_label=False,
            lines=1,
            max_lines=4,
            scale=8,
            submit_btn=False,
            elem_id="message-box",
        )

        send_button = gr.Button(
            "➤",
            variant="primary",
            scale=0,
            elem_id="send-button",
        )

    send_button.click(
        fn=respond,
        inputs=[message_box, chatbot],
        outputs=[message_box, chatbot],
    )

    message_box.submit(
        fn=respond,
        inputs=[message_box, chatbot],
        outputs=[message_box, chatbot],
    )


if __name__ == "__main__":
    demo.launch(show_error=True)
