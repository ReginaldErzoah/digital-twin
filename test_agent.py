
from digital_twin.knowledge_index import build_knowledge_index
from digital_twin.agent import process_question


# Build the knowledge index
knowledge_index = build_knowledge_index("data/knowledge.md")


# Questions to test
questions = [
    "Tell me about Asaase Sense.",
    "What are Reginald's technical skills?",
    "What is his favourite football club?",
    ""
]


# Process each question through the agent
for question in questions:

    print("\n" + "=" * 70)
    print(f"QUESTION: {question}")
    print("=" * 70)

    response = process_question(
        question,
        knowledge_index
    )

    print(f"\nRESPONSE:\n{response}")
