
import os
import sys
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent

load_dotenv(PROJECT_ROOT / ".env")

sys.path.insert(0, str(PROJECT_ROOT / "src"))

if not os.getenv("GEMINI_API_KEY"):
    raise RuntimeError(
        "GEMINI_API_KEY is missing. Configure it in Hugging Face Secrets."
    )


from digital_twin.document_loader import load_document
from digital_twin.chunker import chunk_document
from digital_twin.embeddings import embed_documents
from digital_twin.vector_store import create_vector_store, store_chunks


def initialize_knowledge_base():
    """Build the ChromaDB index when it does not already exist."""

    knowledge_file = PROJECT_ROOT / "data" / "knowledge.md"

    if not knowledge_file.exists():
        raise FileNotFoundError(
            f"Knowledge file not found: {knowledge_file}"
        )

    _, collection = create_vector_store()

    if collection.count() == 0:
        content = load_document(str(knowledge_file))
        chunks = chunk_document(content)

        if not chunks:
            raise ValueError("The knowledge base contains no chunks.")

        embeddings = embed_documents(
            [chunk["text"] for chunk in chunks]
        )

        store_chunks(collection, chunks, embeddings)

        print(f"Indexed {collection.count()} knowledge chunks.")

    else:
        print(f"Loaded {collection.count()} existing knowledge chunks.")


initialize_knowledge_base()

from digital_twin.app import demo


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
    )
