import json
from handler import run_task
from logger import LOG_FILE


def show(res):
    print(f"\n=== {res['label']} ===")
    print(f"ok={res['ok']} | attempts={res['attempts']} | tokens={res['tokens']}")
    if res["ok"]:
        print(json.dumps(res["data"], indent=2))
    else:
        print(f"error: {res['error']}")
        print(f"raw: {res['raw']!r}")


if __name__ == "__main__":
    # 1. Successful structured JSON response
    show(run_task("explainer", "API latency", label="Exp 1 - Valid JSON"))

    # 2 & 3. Real malformed (plain-text) response + retry + graceful failure
    show(run_task("plain_text", "Edge AI", label="Exp 2 & 3 - Invalid + Handled"))

    # 4. Prompt swap with zero changes to core code
    show(run_task("flashcard", "Edge AI vs Cloud AI", label="Exp 4 - Swapped Prompt"))

    # Non-determinism check: same prompt and input, two separate calls
    a = run_task("explainer", "Tokenization in LLMs", label="Non-Determinism A")
    b = run_task("explainer", "Tokenization in LLMs", label="Non-Determinism B")
    show(a)
    show(b)
    if a["ok"] and b["ok"]:
        print(f"\nExact raw text identical? {a['raw'] == b['raw']}")

    print(f"\nTrace log saved to: {LOG_FILE}")