
import re
from urllib.parse import urlparse


def extract_vendor_details(text):
    """
    Extract basic vendor information from invoice text.
    """

    details = {
        "vendor_name": None,
        "email": None,
        "website": None,
        "phone": None
    }

    # Extract email
    email_match = re.search(
        r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
        text
    )

    if email_match:
        details["email"] = email_match.group()

    # Extract website
    website_match = re.search(
        r'https?://[^\s]+|www\.[^\s]+',
        text,
        re.IGNORECASE
    )

    if website_match:
        details["website"] = website_match.group()

    # Extract phone number
    phone_match = re.search(
        r'(?:\+?\d[\d\s()-]{7,}\d)',
        text
    )

    if phone_match:
        details["phone"] = phone_match.group().strip()

    # Basic vendor name extraction
    name_match = re.search(
        r'(?:Vendor Name|Supplier Name|From)\s*[:\-]\s*(.+)',
        text,
        re.IGNORECASE
    )

    if name_match:
        details["vendor_name"] = name_match.group(1).strip()

    return details


def verify_vendor(details):
    """
    Perform basic vendor information checks.
    """

    issues = []

    if not details.get("vendor_name"):
        issues.append("Vendor name is missing.")

    if not details.get("email"):
        issues.append("Vendor email is missing.")

    if not details.get("phone"):
        issues.append("Vendor phone number is missing.")

    email = details.get("email")

    if email:
        if not re.fullmatch(
            r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
            email
        ):
            issues.append("Invalid email format.")

    website = details.get("website")

    if website:
        if website.startswith("www."):
            website = "https://" + website

        parsed = urlparse(website)

        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            issues.append("Invalid website URL.")

        if parsed.scheme == "http":
            issues.append("Website does not use HTTPS.")

    return {
        "verified": len(issues) == 0,
        "issues": issues,
        "status": "CHECK REQUIRED" if issues else "BASIC CHECK PASSED"
    }
