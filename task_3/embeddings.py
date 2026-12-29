import json
import os
from pathlib import Path
from urllib import error, request

EMBED_MODEL = "gemini-embedding-001"
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"


class EmbeddingError(RuntimeError):
    pass


def _load_api_key() -> str:
    key = os.environ.get("API_KEY") or os.environ.get("GEMINI_API_KEY")
    if key:
        return key.strip()
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() in ("API_KEY", "GEMINI_API_KEY"):
                return v.strip().strip('"').strip("'")
    raise EmbeddingError("Missing API_KEY in environment or root .env")


def embed_text(text: str, task_type: str = "RETRIEVAL_DOCUMENT", model: str = EMBED_MODEL) -> list[float]:
    api_key = _load_api_key()
    url = f"{BASE_URL}/{model}:embedContent"
    payload = {
        "model": f"models/{model}",
        "content": {"parts": [{"text": text}]},
        "taskType": task_type,
    }
    req = request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )
    try:
        with request.urlopen(req, timeout=30) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise EmbeddingError(f"HTTP {exc.code}: {detail}") from exc
    except Exception as exc:
        raise EmbeddingError(f"Embedding request failed: {exc}") from exc

    values = body.get("embedding", {}).get("values")
    if not isinstance(values, list) or not values:
        raise EmbeddingError("Embedding response missing values vector")
    return [float(x) for x in values]
