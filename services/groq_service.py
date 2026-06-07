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

from groq import Groq

from config.settings import (
    GROQ_API_KEY
)

client = Groq(
    api_key=GROQ_API_KEY
)


def generate_response(prompt):

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3,

        max_tokens=1000
    )

    return (
        response
        .choices[0]
        .message
        .content
    )