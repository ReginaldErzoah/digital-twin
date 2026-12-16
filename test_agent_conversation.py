
from digital_twin.knowledge_index import build_knowledge_index
from digital_twin.agent import process_question
from digital_twin.conversation import create_conversation


knowledge_index = build_knowledge_index("data/knowledge.md")

conversation = create_conversation()

questions = [
    "Tell me about Asaase Sense.",
    "What are its objectives?",
    "What is its architecture?",
    "What is its development status?",
    "What technologies does it use?",
    "What is its favourite football club?"
]


for question in questions:

    print("\n" + "=" * 70)
    print("USER:", question)
    print("=" * 70)

    response = process_question(
        question,
        knowledge_index,
        conversation
    )

    print("\nAGENT:", response)

    print("\nCURRENT TOPIC:", conversation["current_topic"])
