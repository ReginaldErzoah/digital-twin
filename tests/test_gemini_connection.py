import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


def test_gemini_connection():
    """Verify that the Gemini API can generate an embedding."""

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    assert api_key, "GEMINI_API_KEY is missing from the .env file."

    client = genai.Client(api_key=api_key)

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents="Testing the Gemini API connection.",
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT",
            output_dimensionality=768,
        ),
    )

    assert response.embeddings is not None
    assert len(response.embeddings) > 0

    embedding = response.embeddings[0]

    assert embedding.values is not None
    assert len(embedding.values) == 768

    print("Gemini API connection successful.")
    print(f"Embedding dimensions: {len(embedding.values)}")
    print(f"First five values: {embedding.values[:5]}")
