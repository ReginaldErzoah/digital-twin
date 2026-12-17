
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

MODEL_NAME = "gemini-embedding-001"
OUTPUT_DIMENSIONALITY = 768

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is missing. Add it to your .env file."
    )

client = genai.Client(api_key=api_key)


def embed_documents(texts: list[str]) -> list[list[float]]:
    """Generate embeddings for document chunks."""

    if not texts:
        return []

    response = client.models.embed_content(
        model=MODEL_NAME,
        contents=texts,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT",
            output_dimensionality=OUTPUT_DIMENSIONALITY,
        ),
    )

    return [
        embedding.values
        for embedding in response.embeddings
    ]


def embed_query(text: str) -> list[float]:
    """Generate an embedding for a visitor's question."""

    if not text.strip():
        raise ValueError("Query cannot be empty.")

    response = client.models.embed_content(
        model=MODEL_NAME,
        contents=text,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=OUTPUT_DIMENSIONALITY,
        ),
    )

    return response.embeddings[0].values
