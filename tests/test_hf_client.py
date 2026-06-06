import os
from dotenv import load_dotenv

from huggingface_hub import (
    InferenceClient
)

load_dotenv()

client = InferenceClient(
    token=os.getenv(
        "HF_API_TOKEN"
    )
)

print(
    "HF Client Created Successfully"
)