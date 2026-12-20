import json
import os
import urllib.request
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")

prompt = input("Enter prompt: ")

url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
payload = {
    "contents": [
        {"parts": [{"text": prompt}]}
    ]
}

req = urllib.request.Request(
    url,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode("utf-8"))

print(data["candidates"][0]["content"]["parts"][0]["text"])