import re

OUTPUT_BLOCKLIST = {"password", "secret", "confidential", "exploit"}

def check_output(text: str) -> tuple[bool, str]:
    words = set(re.findall(r"[a-z']+", text.lower()))
    for banned in OUTPUT_BLOCKLIST:
        if banned in words:
            return False, f"blocked word found: {banned}"
    return True, "ok"