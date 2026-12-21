PROMPTS = {
    "explainer": {
        "system": (
            "Explain the topic in plain English. Return ONLY a valid JSON object "
            "with no markdown fences or extra text. Required keys: "
            "concept (non-empty str), summary (non-empty str), key_points (non-empty list of str)."
        ),
        "user": "Explain this for a first-year engineering student:\n{input}",
        "mime": "application/json",
        "schema": {
            "concept": str,
            "summary": str,
            "key_points": list,
        },
    },
    "flashcard": {
        "system": (
            "Create one concise revision flashcard. Return ONLY a valid JSON object "
            "with no markdown fences or extra text. Required keys: "
            "term (non-empty str), definition (non-empty str), example (non-empty str)."
        ),
        "user": "Make a flashcard for:\n{input}",
        "mime": "application/json",
        "schema": {
            "term": str,
            "definition": str,
            "example": str,
        },
    },
    "plain_text": {
        "system": "Reply with one short plain sentence. Do not output JSON, braces, or code blocks.",
        "user": "Summarize in one sentence:\n{input}",
        "mime": None,
        "schema": {
            "concept": str,
            "summary": str,
        },
    },
}