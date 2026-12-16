
from digital_twin.knowledge_index import build_knowledge_index
from digital_twin.retriever import retrieve_documents


# Build the knowledge index
knowledge_index = build_knowledge_index("data/knowledge.md")


# Questions to evaluate
questions = [
    "Tell me about Asaase Sense.",
    "What are Reginald's technical skills?",
    "What is his favourite football club?"
]


# Retrieve and display the top five results
for question in questions:

    print("\n" + "=" * 70)
    print(f"QUESTION: {question}")
    print("=" * 70)

    results = retrieve_documents(
        question,
        knowledge_index,
        top_k=5
    )

    if not results:
        print("No results found.")
        continue

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")
        print(f"Similarity Score: {result['score']:.4f}")
        print(f"Retrieved Chunk:\n{result['chunk'][:300]}...")
