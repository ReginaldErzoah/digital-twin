from digital_twin.document_loader import load_document
from digital_twin.text_processor import preprocess_text
from digital_twin.text_chunker import chunk_text
from digital_twin.tfidf import calculate_idf, calculate_tfidf


def build_knowledge_index(file_path, chunk_size=150):
    """
    Load a knowledge document, create structured chunks,
    preprocess their content, and build TF-IDF vectors.
    """

    document = load_document(file_path)

    # Step 1: Create structured chunks
    chunks = chunk_text(document, chunk_size)

    # Step 2: Extract and preprocess chunk content
    processed_chunks = []

    for chunk in chunks:
        processed_content = preprocess_text(chunk["content"])
        processed_chunks.append(processed_content)

    # Step 3: Calculate IDF scores
    idf_scores = calculate_idf(processed_chunks)

    # Step 4: Generate TF-IDF vectors
    vectors = calculate_tfidf(processed_chunks)

    # Step 5: Assemble the knowledge index
    knowledge_index = {
        "chunks": chunks,
        "processed_chunks": processed_chunks,
        "vectors": vectors,
        "idf_scores": idf_scores
    }

    return knowledge_index