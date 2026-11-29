
import re

SUSPICIOUS_KEYWORDS = [
    "urgent payment",
    "immediate bank transfer",
    "account details changed",
    "new bank account",
    "payment to personal account",
    "unverified payment link",
    "confidential information",
    "wire transfer immediately"
]


def detect_suspicious_content(text):

    if not isinstance(text, str):
        return []

    findings = []

    for keyword in SUSPICIOUS_KEYWORDS:

        if keyword.lower() in text.lower():
            findings.append({
                "keyword": keyword,
                "reason": "Potentially suspicious invoice content"
            })

    # Detect URLs in invoice text
    urls = re.findall(
        r"https?://[^\s]+",
        text,
        re.IGNORECASE
    )

    for url in urls:
        findings.append({
            "keyword": url,
            "reason": "Invoice contains an external URL"
        })

    return findings
