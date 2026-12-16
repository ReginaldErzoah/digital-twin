
from digital_twin.decision_engine import select_action


questions = [
    "Tell me about Asaase Sense.",
    "What are its objectives?",
    "What is its architecture?",
    "What is its development status?",
    "What technologies does it use?",
    "What is its favourite football club?"
]


for question in questions:

    decision = select_action(question)

    print("\n" + "=" * 60)
    print("QUESTION:", question)
    print("ACTION:", decision["action"])
    print("INTENT:", decision["intent"])
    print("REASON:", decision["reason"])
