
from digital_twin.knowledge_index import build_knowledge_index
from digital_twin.retriever import retrieve_documents
from digital_twin.decision_engine import evaluate_results
from digital_twin.conversation import create_conversation, resolve_follow_up

knowledge_index = build_knowledge_index("data/knowledge.md")

conversation = create_conversation()
conversation["current_topic"] = "Asaase Sense"

question = "What technologies does it use?"

resolved_question = resolve_follow_up(
    question,
    conversation
)

print("RESOLVED QUESTION:")
print(resolved_question)

results = retrieve_documents(
    resolved_question,
    knowledge_index,
    top_k=5
)

print("\nRETRIEVED RESULTS:")

for result in results:
    print("\nHeading:", result["heading"])
    print("Score:", result["score"])
    print("Content:", result["chunk"][:300])

evaluation = evaluate_results(
    results,
    question=resolved_question
)

print("\nEVALUATION:")
print(evaluation)
