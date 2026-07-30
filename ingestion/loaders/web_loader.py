# import requests

# from bs4 import BeautifulSoup


# def load_webpage(url):

#     response = requests.get(
#         url,
#         timeout=30,
#         headers={
#             "User-Agent":
#             "Mozilla/5.0"
#         }
#     )

#     response.raise_for_status()

#     soup = BeautifulSoup(
#         response.text,
#         "html.parser"
#     )

#     text = soup.get_text(
#         separator=" ",
#         strip=True
#     )

#     return text

import requests

from bs4 import BeautifulSoup


def load_webpage(url):

    print("WEB LOADER START")

    response = requests.get(
        url,
        timeout=30,
        headers={
            "User-Agent":
            "Mozilla/5.0"
        }
    )

    print(
        "STATUS:",
        response.status_code
    )

    response.raise_for_status()

    print("HTML RECEIVED")

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    print("SOUP CREATED")

    text = soup.get_text(
        separator=" ",
        strip=True
    )

    print("TEXT EXTRACTED")

    return text