import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from dotenv import load_dotenv

ROOT_ENV = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ROOT_ENV)

API_KEY = os.getenv("API_KEY", "").strip()
MODEL = os.getenv("MODEL_NAME", "").strip() or "gemini-3.5-flash-lite"


class LLMError(Exception):
    def __init__(self, msg, raw=None):
        super().__init__(msg)
        self.raw = raw


def call_llm(system_text, user_text, mime="application/json", timeout=30):
    if not API_KEY:
        raise LLMError(f"Missing API_KEY in {ROOT_ENV}")

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    payload = {
        "systemInstruction": {"parts": [{"text": system_text}]},
        "contents": [{"role": "user", "parts": [{"text": user_text}]}],
    }
    if mime:
        payload["generationConfig"] = {"responseMimeType": mime}

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": API_KEY},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        raise LLMError(f"HTTP {e.code}: {e.reason}", raw=err_body) from e
    except (urllib.error.URLError, TimeoutError) as e:
        raise LLMError(f"Network error: {e}") from e

    try:
        data = json.loads(body)
    except json.JSONDecodeError as e:
        raise LLMError(f"Non-JSON API body: {e}", raw=body) from e

    candidates = data.get("candidates") or []
    if not candidates:
        raise LLMError("No candidates returned", raw=body)

    parts = candidates[0].get("content", {}).get("parts") or []
    text = "".join(p["text"] for p in parts if isinstance(p, dict) and "text" in p)
    if not text:
        raise LLMError("Candidate had no text parts", raw=body)

    tokens = data.get("usageMetadata", {}).get("totalTokenCount")
    return text, tokens