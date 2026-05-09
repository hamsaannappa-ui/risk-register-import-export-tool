import bleach
import re

# Prompt injection patterns
BLOCKED_PATTERNS = [
    "ignore previous instructions",
    "system prompt",
    "bypass security",
    "jailbreak",
    "act as administrator",
    "developer mode"
]

# SQL injection patterns
SQL_PATTERNS = [
    r"(\bor\b\s+1=1)",
    r"(--)",
    r"(drop\s+table)",
    r"(union\s+select)"
]


def sanitize_input(text):

    # Empty validation
    if not text:
        return None

    # Remove dangerous HTML tags
    cleaned = bleach.clean(
        text,
        tags=[],
        strip=True
    )

    # Convert to lowercase
    lower_text = cleaned.lower()

    # Prompt injection detection
    for pattern in BLOCKED_PATTERNS:

        if pattern in lower_text:
            return None

    # SQL injection detection
    for pattern in SQL_PATTERNS:

        if re.search(pattern, lower_text):
            return None

    return cleaned