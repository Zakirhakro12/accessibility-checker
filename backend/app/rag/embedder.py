from google import genai
from google.genai import types

from app.config import settings

SIZE = 768


def embed(text: str) -> list[float]:
    """Ask the Gemini model for 768 numbers that describe the meaning of the text."""
    client = genai.Client(api_key=settings.gemini_api_key)
    result = client.models.embed_content(
        model=settings.gemini_embedding_model,
        contents=text,
        config=types.EmbedContentConfig(output_dimensionality=SIZE),
    )
    return result.embeddings[0].values