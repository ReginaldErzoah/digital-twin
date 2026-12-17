from digital_twin import rag_pipeline


def test_ask_question(monkeypatch):
    """Test the complete RAG pipeline."""

    retrieved_chunks = [
        {
            "text": "Asaase Sense is an environmental data intelligence platform.",
            "heading": "5.1 Asaase Sense",
            "chunk_index": 0,
            "distance": 0.2,
            "similarity": 0.8,
        }
    ]

    def mock_retrieve(query, collection, top_k):
        return retrieved_chunks

    def mock_generate(question, chunks):
        return "Asaase Sense is an environmental data intelligence platform."

    monkeypatch.setattr(
        rag_pipeline,
        "retrieve_relevant_chunks",
        mock_retrieve,
    )

    monkeypatch.setattr(
        rag_pipeline,
        "generate_answer",
        mock_generate,
    )

    answer = rag_pipeline.ask_question(
        "What is Asaase Sense?"
    )

    assert "environmental data intelligence platform" in answer


def test_ask_question_rejects_empty_question():
    """Test that an empty question raises ValueError."""

    try:
        rag_pipeline.ask_question("")
        assert False, "Expected ValueError was not raised."
    except ValueError as error:
        assert "Question cannot be empty" in str(error)


def test_ask_question_rejects_invalid_top_k():
    """Test that top_k must be positive."""

    try:
        rag_pipeline.ask_question(
            "What is Asaase Sense?",
            top_k=0,
        )
        assert False, "Expected ValueError was not raised."
    except ValueError as error:
        assert "top_k must be greater than zero" in str(error)
