from google import genai

from config.settings import (
    GEMINI_API_KEY
)

client = genai.Client(
    api_key=GEMINI_API_KEY
)

text = """
Artificial Intelligence Index Report 2026.
The AI Index is an independent initiative
at Stanford HAI.
"""

print(
    "Before API Call"
)

response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=text
)

print(
    "After API Call"
)

print(
    len(
        response.embeddings[0].values
    )
)