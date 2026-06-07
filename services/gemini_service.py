# from google import genai

# from config.settings import (
#     GEMINI_API_KEY
# )

# client = genai.Client(
#     api_key=GEMINI_API_KEY
# )


# def generate_response(prompt):

#     response = client.models.generate_content(
#         model="gemini-2.5-flash",
#         contents=prompt
#     )

#     return response.text

from google import genai
from config.settings import GEMINI_API_KEY
import time

client = genai.Client(
    api_key=GEMINI_API_KEY
)


def generate_response(prompt):

    retries = 3

    for attempt in range(retries):

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            return response.text

        except Exception as e:

            print(
                f"Attempt {attempt + 1} failed"
            )

            print(e)

            if attempt < retries - 1:

                time.sleep(5)

            else:

                raise