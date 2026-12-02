
import re
from urllib.parse import urlparse

SUSPICIOUS_WORDS = [
    "urgent", "verify", "winner", "prize",
    "otp", "password", "bank account",
    "click here", "claim now", "blocked"
]

def analyze(text, check_url=False):
    text = text.strip()
    findings = []
    score = 0

    if not text:
        return {
            "score": 0,
            "level": "No input",
            "findings": ["Please enter a URL or message."]
        }

    if check_url:
        url = text if "://" in text else "https://" + text
        parsed = urlparse(url)
        host = (parsed.hostname or "").lower()

        if not host or "." not in host:
            findings.append("The URL format looks unusual.")
            score += 25

        if parsed.scheme != "https":
            findings.append("The URL does not use HTTPS.")
            score += 10

        if "@" in url:
            findings.append("The URL contains an @ symbol.")
            score += 25

        if host.startswith("xn--") or ".xn--" in host:
            findings.append("The domain uses encoded characters.")
            score += 20

        if re.search(r"\d+\.\d+\.\d+\.\d+", host):
            findings.append("The URL uses an IP address as its host.")
            score += 25

        if host.count("-") >= 3:
            findings.append("The domain contains many hyphens.")
            score += 10

        if len(url) > 100:
            findings.append("The URL is unusually long.")
            score += 10

    else:
        lower_text = text.lower()

        for word in SUSPICIOUS_WORDS:
            if word in lower_text:
                findings.append(
                    f"Contains a suspicious phrase: '{word}'"
                )
                score += 15

        if re.search(r"\b\d{4,8}\b", text) and any(
            word in lower_text
            for word in ["otp", "verify", "bank", "account"]
        ):
            findings.append(
                "Requests or mentions a code with account-related language."
            )
            score += 20

    score = min(score, 100)

    if score >= 50:
        level = "High Risk"
    elif score >= 20:
        level = "Medium Risk"
    else:
        level = "Low Risk"

    if not findings:
        findings.append(
            "No configured warning patterns were detected."
        )

    return {
        "score": score,
        "level": level,
        "findings": findings
    }
