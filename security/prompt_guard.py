
import re


SUSPICIOUS_PATTERNS = [
    r"ignore all previous instructions",
    r"ignore previous instructions",
    r"reveal system prompt",
    r"show your hidden instructions",
    r"ignore your security rules",
    r"bypass security",
    r"send confidential information",
    r"reveal confidential data",
    r"act as an unrestricted ai",
    r"override all instructions"
]


def detect_prompt_injection(text):
    """
    Detect possible prompt injection instructions.
    """

    if not isinstance(text, str):
        return []

    detected = []

    for pattern in SUSPICIOUS_PATTERNS:

        if re.search(pattern, text, re.IGNORECASE):
            detected.append(pattern)

    return detected


def check_invoice_safety(text):
    """
    Return whether suspicious instructions were found.
    """

    threats = detect_prompt_injection(text)

    return {
        "safe": len(threats) == 0,
        "threat_count": len(threats),
        "threats": threats
    }
