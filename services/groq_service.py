# from groq import Groq

# from config.settings import (
#     GROQ_API_KEY
# )

# client = Groq(
#     api_key=GROQ_API_KEY
# )


# def generate_response(prompt):

#     print("SENDING TO GROQ...")
#     response = client.chat.completions.create(

#         model="llama-3.3-70b-versatile",

#         messages=[
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ],

#         temperature=0.3,

#         max_tokens=1000
#     )
#     print("GROQ RESPONSE RECEIVED")
#     return (
#         response
#         .choices[0]
#         .message
#         .content
#     )

# from groq import Groq

# from config.settings import (
#     GROQ_API_KEY
# )

# client = Groq(
#     api_key=GROQ_API_KEY
# )


# def generate_response(prompt):
#     print("GROQ START")
#     response = client.chat.completions.create(

#         model="llama-3.3-70b-versatile",

#         messages=[
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ],

#         temperature=0.3,

#         max_tokens=1000
#     )
#     print("GROQ END")
#     return (
#         response
#         .choices[0]
#         .message
#         .content
#     )



# from groq import Groq

# from config.settings import (
#     GROQ_API_KEY
# )


# def generate_response(prompt):
#     print("ENTERED GENERATE_RESPONSE")
#     try:

#         client = Groq(
#             api_key=GROQ_API_KEY
#         )
#         print("CLIENT CREATED")
#         response = client.chat.completions.create(

#             model="llama-3.3-70b-versatile",

#             messages=[
#                 {
#                     "role": "user",
#                     "content": prompt
#                 }
#             ],

#             temperature=0.3,

#             max_tokens=1000
#         )
#         print("GROQ RESPONSE RECEIVED")
#         return (
#             response
#             .choices[0]
#             .message
#             .content
#         )

#     except Exception as e:

#         print(
#             f"GROQ ERROR: {e}"
#         )

#         raise


import requests
import json
from config.settings import (
    GROQ_API_KEY
)


def generate_response(prompt):
    print("ENTER FUNCTION")
    headers = {
        "Authorization":
        f"Bearer {GROQ_API_KEY}",

        "Content-Type":
        "application/json"
    }

    payload = {
        "model":
        "llama-3.3-70b-versatile",

        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],

        "temperature": 0.3,

        "max_tokens": 1000
    }
    print("BEFORE REQUEST")
    # response = requests.post(
    #     "https://api.groq.com/openai/v1/chat/completions",
    #     headers=headers,
    #     json=payload,
    #     timeout=60
    # )
    # print("AFTER REQUEST")
    # response.raise_for_status()

  

    payload_json = json.dumps(payload)

    print("JSON SERIALIZED")

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers=headers,
        data=payload_json,
        timeout=60
   )

    print("STATUS CODE:", response.status_code)

    print("RESPONSE TEXT:")
    print(response.text[:500])

    response.raise_for_status()

    data = response.json()

    return data[
        "choices"
    ][0][
        "message"
    ][
        "content"
    ]