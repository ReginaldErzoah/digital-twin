
from digital_twin.document_loader import load_document
from digital_twin.text_chunker import chunk_text


document = load_document("data/knowledge.md")

chunks = chunk_text(document, chunk_size=150)

print(f"Total chunks: {len(chunks)}")

for index, chunk in enumerate(chunks, start=1):

    print("\n" + "=" * 70)
    print(f"CHUNK {index}")
    print("=" * 70)

    print(f"Heading: {chunk['heading']}")
    print(f"Parent: {chunk['parent_heading']}")
    print(f"Word count: {len(chunk['content'].split())}")

    print("\nContent:")
    print(chunk["content"][:500])
