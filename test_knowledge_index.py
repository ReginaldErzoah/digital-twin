from digital_twin.knowledge_index import build_knowledge_index


knowledge_index = build_knowledge_index("data/knowledge.md")

print("Total chunks:", len(knowledge_index["chunks"]))
print("Total vectors:", len(knowledge_index["vectors"]))
print("Total IDF terms:", len(knowledge_index["idf_scores"]))

print("\nFirst indexed chunk:")

print(knowledge_index["chunks"][0])
