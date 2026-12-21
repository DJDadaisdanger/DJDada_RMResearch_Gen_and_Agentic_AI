# Task 2 - Controlled LLM Module

Minimal, framework-free Python module (`urllib` + `python-dotenv`) reading `.env` from the repo root.

## Files
- `prompts.py` - prompt templates and expected JSON schemas
- `llm.py` - raw Gemini REST API call (`x-goog-api-key`, separated `systemInstruction` and `contents`)
- `validator.py` - strict JSON parsing and key/type checks
- `handler.py` - retry loop and graceful failure return
- `logger.py` - append-only trace log (`trace.jsonl`)
- `main.py` - runs Experiments 1-4 and the non-determinism check

## Design Notes
1. **Prompt separation:** Prompts and expected schemas live in `prompts.py`, while `llm.py` sends `systemInstruction` and `contents` separately. Swapping from `explainer` to `flashcard` needs no edits to core logic.
2. **Output validity:** Templates request JSON only (with `responseMimeType: "application/json"` on valid-contract prompts). `validator.py` parses with strict `json.loads` and checks required keys and non-empty types before data is returned.
3. **Failure handling:** `handler.py` retries up to 2 times on API or validation errors, logs every attempt to `trace.jsonl` (prompt, raw reply, error, tokens; no API key), and returns `{"ok": False, "error": ...}` instead of silently accepting bad output.
4. **One limitation:** Retries resend the same prompt without telling the model what validation error occurred, and validation only covers top-level keys and simple types (`str` / non-empty list of `str`).

## Non-Determinism
Same input can return different text across runs even when every run passes schema validation (tested at the end of `main.py`).

## Run
From repo root (with `API_KEY=...` in root `.env`):
```cmd
pip install python-dotenv
python task_2\main.py
```