from llm import LLMError, call_llm
from logger import log_trace
from prompts import PROMPTS
from validator import ValidationError, validate_output


def run_task(prompt_name, user_input, label="run", retries=2):
    """
    Runs one stateless prompt with validation, retries, and trace logging.
    Note: LLMs are non-deterministic - identical inputs can produce different
    wording or values across calls even when the JSON schema passes.
    """
    tpl = PROMPTS[prompt_name]
    system = tpl["system"]
    user = tpl["user"].replace("{input}", user_input)
    last_err = None
    last_raw = None
    last_tokens = None

    for attempt in range(1, retries + 2):
        try:
            raw, tokens = call_llm(system, user, mime=tpl["mime"])
            last_raw, last_tokens = raw, tokens
        except LLMError as e:
            last_err, last_raw = str(e), e.raw
            log_trace(label, prompt_name, attempt, system, user, last_raw, "api_error", last_err)
            continue

        try:
            data = validate_output(raw, tpl["schema"])
        except ValidationError as e:
            last_err = str(e)
            log_trace(label, prompt_name, attempt, system, user, raw, "validation_error", last_err, tokens)
            continue

        log_trace(label, prompt_name, attempt, system, user, raw, "ok", None, tokens)
        return {"ok": True, "label": label, "attempts": attempt, "data": data, "raw": raw, "tokens": tokens}

    return {"ok": False, "label": label, "attempts": retries + 1, "error": last_err, "raw": last_raw, "tokens": last_tokens}