import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import google.generativeai as genai

from config.settings import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

for model in genai.list_models():
    print(model.name)