from digital_twin.knowledge_index import build_knowledge_index
from digital_twin.retriever import retrieve_documents


knowledge_index = build_knowledge_index("data/knowledge.md")

questions = [
    "Tell me about Asaase Sense.",
    "What are Reginald's technical skills?",
    "What is his favourite football club?"
]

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

        print(f"\nRESULT {index}")
        print(f"Final Score: {result['score']:.4f}")
        print(f"Content Score: {result['content_score']:.4f}")
        print(f"Heading Score: {result['heading_score']:.4f}")
        print(f"Heading: {result['heading']}")
        print(f"Parent: {result['parent_heading']}")
        print(f"Content: {result['chunk'][:300]}...")