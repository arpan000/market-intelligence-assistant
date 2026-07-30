import requests

print("BEFORE REQUEST")

response = requests.get(
    "https://en.wikipedia.org/wiki/Artificial_intelligence",
    timeout=30,
    headers={
        "User-Agent": "Mozilla/5.0"
    }
)

print("STATUS:", response.status_code)

print(
    "LENGTH:",
    len(response.text)
)