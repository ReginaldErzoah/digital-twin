from digital_twin.document_loader import load_document
from digital_twin.text_processor import preprocess_text
from digital_twin.text_chunker import chunk_text
from digital_twin.tfidf import calculate_idf, calculate_tfidf


def build_knowledge_index(file_path, chunk_size=100):
    """
    Load, chunk and index a knowledge document.

    Original chunks are preserved for responses.
    Processed chunks are used for retrieval.
    """

    # Load the original document
    document = load_document(file_path)

    # Split the original document into chunks
    original_chunks = chunk_text(document, chunk_size)

    # Normalize each chunk for retrieval
    processed_chunks = []

    for chunk in original_chunks:
        processed_chunk = preprocess_text(chunk)
        processed_chunks.append(processed_chunk)

    # Calculate word importance
    idf_scores = calculate_idf(processed_chunks)

    # Build TF-IDF vectors
    vectors = calculate_tfidf(processed_chunks)

    # Store the knowledge index
    knowledge_index = {
        "chunks": original_chunks,
        "processed_chunks": processed_chunks,
        "vectors": vectors,
        "idf_scores": idf_scores
    }

    return knowledge_index
