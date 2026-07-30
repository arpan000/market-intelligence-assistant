import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)

HF_API_TOKEN = os.getenv(
    "HF_API_TOKEN"
)
GROQ_API_KEY = os.getenv(
    "GROQ_API_KEY" 
)

TAVILY_API_KEY = os.getenv(
    "TAVILY_API_KEY"
)