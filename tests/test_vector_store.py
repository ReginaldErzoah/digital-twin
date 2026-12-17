
from digital_twin.vector_store import create_vector_store, store_chunks


def test_create_vector_store(tmp_path):
    """Test that a persistent vector store can be created."""

    client, collection = create_vector_store(tmp_path)

    assert client is not None
    assert collection.name == "digital_twin_knowledge"
    assert collection.count() == 0


def test_store_chunks(tmp_path):
    """Test that chunks and embeddings are stored."""

    _, collection = create_vector_store(tmp_path)

    chunks = [
        {
            "text": "Asaase Sense is an environmental intelligence platform.",
            "heading": "Projects",
            "chunk_index": 0,
        },
        {
            "text": "UDAQE is a data quality assessment tool.",
            "heading": "Projects",
            "chunk_index": 1,
        },
    ]

    embeddings = [
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6],
    ]

    store_chunks(collection, chunks, embeddings)

    assert collection.count() == 2

    results = collection.get(
        ids=["chunk-0", "chunk-1"],
        include=["documents", "metadatas"],
    )

    documents = results["documents"]
    metadatas = results["metadatas"]

    assert documents is not None
    assert metadatas is not None

    assert len(documents) == 2
    assert documents[0] == chunks[0]["text"]
    assert documents[1] == chunks[1]["text"]

    assert metadatas[0]["heading"] == "Projects"
    assert metadatas[1]["chunk_index"] == 1


def test_store_chunks_updates_existing_records(tmp_path):
    """Test that storing existing IDs updates their records."""

    _, collection = create_vector_store(tmp_path)

    original_chunks = [
        {
            "text": "Original content.",
            "heading": "Projects",
            "chunk_index": 0,
        }
    ]

    updated_chunks = [
        {
            "text": "Updated content.",
            "heading": "Updated Projects",
            "chunk_index": 0,
        }
    ]

    embeddings = [[0.1, 0.2, 0.3]]

    store_chunks(collection, original_chunks, embeddings)
    store_chunks(collection, updated_chunks, embeddings)

    assert collection.count() == 1

    results = collection.get(
        ids=["chunk-0"],
        include=["documents", "metadatas"],
    )

    documents = results["documents"]
    metadatas = results["metadatas"]

    assert documents is not None
    assert metadatas is not None

    assert documents[0] == "Updated content."
    assert metadatas[0]["heading"] == "Updated Projects"


def test_store_chunks_rejects_mismatched_embeddings(tmp_path):
    """Test that chunks and embeddings must have matching lengths."""

    _, collection = create_vector_store(tmp_path)

    chunks = [
        {
            "text": "Test content.",
            "heading": "Test",
            "chunk_index": 0,
        }
    ]

    embeddings = []

    try:
        store_chunks(collection, chunks, embeddings)
        assert False, "Expected ValueError was not raised."
    except ValueError as error:
        assert "number of chunks must match" in str(error)


def test_store_empty_chunks(tmp_path):
    """Test that an empty chunk list does not store anything."""

    _, collection = create_vector_store(tmp_path)

    result = store_chunks(collection, [], [])

    assert result.count() == 0
