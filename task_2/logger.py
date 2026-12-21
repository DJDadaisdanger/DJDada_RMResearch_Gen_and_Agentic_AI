import json
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent / "trace.jsonl"


def log_trace(label, prompt_name, attempt, system, user, raw, status, error=None, tokens=None):
    entry = {
        "time": datetime.now(timezone.utc).isoformat(),
        "label": label,
        "prompt": prompt_name,
        "attempt": attempt,
        "system": system,
        "user": user,
        "raw": raw,
        "status": status,
        "error": error,
        "tokens": tokens,
    }
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")