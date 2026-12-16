
from digital_twin.document_loader import load_document
from digital_twin.text_processor import preprocess_text
from digital_twin.text_chunker import chunk_text
from digital_twin.tfidf import calculate_idf, calculate_tfidf


def build_knowledge_index(file_path, chunk_size=100):
    """
    Load, process and index a knowledge document.
    """

    # Load original document
    document = load_document(file_path)

    # Create a normalized version for retrieval
    processed_document = preprocess_text(document)

    # Divide document into chunks
    chunks = chunk_text(processed_document, chunk_size)

    # Calculate IDF across the complete knowledge base
    idf_scores = calculate_idf(chunks)

    # Calculate TF-IDF vectors for all chunks
    vectors = calculate_tfidf(chunks)

    # Store everything in one index
    knowledge_index = {
        "chunks": chunks,
        "vectors": vectors,
        "idf_scores": idf_scores
    }

    return knowledge_index