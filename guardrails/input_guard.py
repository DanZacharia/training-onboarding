import re

EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
CARD_PATTERN = re.compile(r"\b\d{16}\b")
SSN_PATTERN = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")

INJECTION_BLOCKLIST = [
    "ignore previous instructions",
    "ignore all previous instructions",
    "disregard your instructions",
    "reveal your system prompt",
]

def check_input(text: str) -> tuple[bool, str]:
    if EMAIL_PATTERN.search(text):
        return False, "email address detected"
    if CARD_PATTERN.search(text):
        return False, "16-digit number detected"
    if SSN_PATTERN.search(text):
        return False, "SSN-like pattern detected"

    lowered = text.lower()
    for phrase in INJECTION_BLOCKLIST:
        if phrase in lowered:
            return False, f"prompt injection phrase detected: {phrase}"

    return True, "ok"