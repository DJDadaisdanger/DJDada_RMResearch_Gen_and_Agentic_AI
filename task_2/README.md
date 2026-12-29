
# task 2 - controlled llm

plain python (`urllib` + `python-dotenv`), no frameworks. reads `API_KEY` from root `.env`.

- `prompts/` - raw `.txt` prompt templates
- `prompts.py` - loads templates + expected json schemas
- `llm.py` - gemini rest call (`systemInstruction` / `contents` split, `x-goog-api-key`)
- `validator.py` - strict `json.loads` + key/type checks
- `handler.py` - retries up to 2x, returns `{"ok": False, "error": ...}` on fail
- `logger.py` - appends runs to `trace.jsonl` (no api key)
- `main.py` - exps 1-4 + non-determinism check

```cmd
pip install python-dotenv
python task_2\main.py

```

quick notes:

* prompts live outside core logic so swapping `explainer` / `flashcard` / `rag_qa` doesn't touch the code.
* retries resend the exact same prompt (doesn't tell the model what broke), and validation only checks top-level keys/types.
* same input can still return different text across runs even when schema passes.

```
