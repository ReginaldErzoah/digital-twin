
from digital_twin.knowledge_index import build_knowledge_index
from digital_twin.retriever import retrieve_documents

from digital_twin.response_generator import (
    identify_question_intent,
    generate_response
)


knowledge_index = build_knowledge_index("data/knowledge.md")


questions = [
    "Tell me about Asaase Sense.",
    "What are its objectives?",
    "What is its architecture?",
    "What is its development status?",
    "What technologies does it use?"
]


for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("INTENT:", identify_question_intent(question))
    print("=" * 70)

    results = retrieve_documents(
        question + " Asaase Sense",
        knowledge_index,
        top_k=5
    )

    relevant_results = [
        result for result in results
        if result["score"] >= 0.25
    ]

    response = generate_response(
        question,
        relevant_results
    )

    print("\nRESPONSE:\n")
    print(response)
