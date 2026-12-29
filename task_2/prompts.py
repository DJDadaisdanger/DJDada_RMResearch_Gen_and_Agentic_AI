from pathlib import Path

PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"
MARKER = "=== USER ==="

_SCHEMAS = {
    "explainer": {
        "mime": "application/json",
        "schema": {"concept": str, "summary": str, "key_points": list},
    },
    "flashcard": {
        "mime": "application/json",
        "schema": {"term": str, "definition": str, "example": str},
    },
    "plain_text": {
        "mime": None,
        "schema": {"concept": str, "summary": str},
    },
    "rag_qa": {
        "mime": "application/json",
        "schema": {"answer": str, "grounded_on_context": bool, "citations": list},
    },
}


def load_prompt(name):
    text = (PROMPTS_DIR / f"{name}.txt").read_text(encoding="utf-8")
    if MARKER not in text:
        raise ValueError(f"Prompt file '{name}.txt' is missing '{MARKER}'")
    system, user = text.split(MARKER, 1)
    return {"system": system.strip(), "user": user.strip(), **_SCHEMAS[name]}


PROMPTS = {name: load_prompt(name) for name in _SCHEMAS}
