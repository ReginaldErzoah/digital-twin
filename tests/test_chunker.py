from digital_twin.chunker import chunk_document


def test_chunk_document_returns_chunks():
    content = """
# Personal Profile

Reginald is a data professional.

# Projects

He is developing Asaase Sense.
"""

    chunks = chunk_document(content)

    assert len(chunks) == 2
    assert chunks[0]["heading"] == "Personal Profile"
    assert chunks[1]["heading"] == "Projects"


def test_chunk_document_handles_empty_content():
    assert chunk_document("") == []


def test_chunk_document_preserves_heading():
    content = "# Projects\n\nAsaase Sense is an environmental intelligence project."

    chunks = chunk_document(content)

    assert "Projects" in chunks[0]["text"]


def test_chunk_document_rejects_invalid_overlap():
    content = "# Projects\n\nSome project information."

    try:
        chunk_document(content, chunk_size=100, chunk_overlap=100)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")
