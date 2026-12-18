import os

from dotenv import load_dotenv      # Load_dotenv ---> reads the API key from .env
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from the .env file")

client = genai.Client(api_key=api_key)      # genai.Client() connects our Python program to Gemini.


def generate_embedding(text: str) -> list:
    """Convert one text chunk into a numerical vector."""

    result = client.models.embed_content(           # Embed_content() sends text to the embedding model.
        model="gemini-embedding-001",
        contents=text,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT"         # RETRIEVAL_DOCUMENT tells Gemini that this text is a document we want to search later
        )
    )

    return result.embeddings[0].values          # result.embeddings[0].values returns the numerical vector.

def generate_embeddings(texts: list) -> list:       
    """Convert multiple text chunks into numerical vectors."""

    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT"
        )
    )

    return [embedding.values for embedding in result.embeddings]

def generate_query_embedding(text: str) -> list:
    """Convert a user's question into a retrieval query vector."""

    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY"
        )
    )

    return result.embeddings[0].values
