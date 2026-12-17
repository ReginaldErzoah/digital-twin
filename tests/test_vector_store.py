import pytest
import chromadb

from digital_twin.vector_store import (
    create_vector_store,
    store_chunks,
)


def test_create_vector_store(tmp_path):
    client, collection = create_vector_store(tmp_path)

    assert isinstance(client, chromadb.ClientAPI)
    assert collection.name == "digital_twin_knowledge"


def test_store_chunks(tmp_path):
    client, collection = create_vector_store(tmp_path)

    chunks = [
        {
            "text": "Asaase Sense is an environmental intelligence platform.",
            "heading": "Asaase Sense",
            "chunk_index": 0,
        },
        {
            "text": "UDAQE is a data quality assessment engine.",
            "heading": "UDAQE",
            "chunk_index": 1,
        },
    ]

    embeddings = [
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6],
    ]

    store_chunks(collection, chunks, embeddings)

    assert collection.count() == 2

    result = collection.get(
        ids=["chunk-0", "chunk-1"],
        include=["documents", "metadatas"],
    )

    assert len(result["documents"]) == 2
    assert result["metadatas"][0]["heading"] == "Asaase Sense"


def test_store_chunks_updates_existing_records(tmp_path):
    client, collection = create_vector_store(tmp_path)

    chunks = [
        {
            "text": "Original content",
            "heading": "Projects",
            "chunk_index": 0,
        }
    ]

    embeddings = [[0.1, 0.2, 0.3]]

    store_chunks(collection, chunks, embeddings)
    store_chunks(collection, chunks, embeddings)

    assert collection.count() == 1


def test_store_chunks_rejects_mismatched_embeddings(tmp_path):
    client, collection = create_vector_store(tmp_path)

    chunks = [
        {
            "text": "Some content",
            "heading": "Projects",
            "chunk_index": 0,
        }
    ]

    with pytest.raises(ValueError):
        store_chunks(collection, chunks, [])


def test_store_empty_chunks(tmp_path):
    client, collection = create_vector_store(tmp_path)

    store_chunks(collection, [], [])

    assert collection.count() == 0
