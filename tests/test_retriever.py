from digital_twin import retriever
from digital_twin.vector_store import create_vector_store, store_chunks


def test_retrieve_relevant_chunks(tmp_path, monkeypatch):
    """Test that the retriever returns relevant stored chunks."""

    _, collection = create_vector_store(tmp_path)

    chunks = [
        {
            "text": "Asaase Sense is an environmental intelligence platform.",
            "heading": "Projects",
            "chunk_index": 0,
        },
        {
            "text": "UDAQE is a universal data quality engine.",
            "heading": "Projects",
            "chunk_index": 1,
        },
    ]

    embeddings = [
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
    ]

    store_chunks(collection, chunks, embeddings)

    # Simulate a query embedding without calling Gemini.
    monkeypatch.setattr(
        retriever,
        "embed_query",
        lambda query: [1.0, 0.0, 0.0],
    )

    results = retriever.retrieve_relevant_chunks(
        "What is Asaase Sense?",
        collection,
        top_k=2,
    )

    assert len(results) == 2
    assert "Asaase Sense" in results[0]["text"]
    assert results[0]["heading"] == "Projects"
    assert results[0]["similarity"] > results[1]["similarity"]


def test_retrieve_rejects_empty_query(tmp_path):
    """Test that an empty query raises ValueError."""

    _, collection = create_vector_store(tmp_path)

    try:
        retriever.retrieve_relevant_chunks("", collection)
        assert False, "Expected ValueError was not raised."
    except ValueError as error:
        assert "Query cannot be empty" in str(error)


def test_retrieve_rejects_invalid_top_k(tmp_path):
    """Test that top_k must be positive."""

    _, collection = create_vector_store(tmp_path)

    try:
        retriever.retrieve_relevant_chunks(
            "What is Asaase Sense?",
            collection,
            top_k=0,
        )
        assert False, "Expected ValueError was not raised."
    except ValueError as error:
        assert "top_k must be greater than zero" in str(error)
