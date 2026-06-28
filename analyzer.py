import re

URGENT_WORDS = [
    "urgent", "immediately", "verify", "suspended",
    "expired", "limited", "act now", "alert",
    "warning", "confirm", "update", "blocked"
]

FINANCIAL_WORDS = [
    "bank", "payment", "credit card", "debit card",
    "invoice", "wallet", "upi", "transaction",
    "refund", "money"
]

CREDENTIAL_WORDS = [
    "password", "login", "otp", "username",
    "pin", "security code", "account"
]


def analyze_email(email):

    text = email.lower()

    score = 0

    reasons = []

    # ---------------- URLs ----------------

    urls = re.findall(r"http[s]?://|www\.", text)

    if urls:
        score += 25
        reasons.append("Contains URL")

    # ---------------- Urgency ----------------

    for word in URGENT_WORDS:
        if word in text:
            score += 8
            reasons.append(f'Urgency word: "{word}"')

    # ---------------- Financial ----------------

    for word in FINANCIAL_WORDS:
        if word in text:
            score += 6
            reasons.append(f'Financial keyword: "{word}"')

    # ---------------- Credentials ----------------

    for word in CREDENTIAL_WORDS:
        if word in text:
            score += 10
            reasons.append(f'Credential request: "{word}"')

    # ---------------- Exclamation Marks ----------------

    if email.count("!") >= 3:
        score += 8
        reasons.append("Too many exclamation marks")

    # ---------------- Capital Letters ----------------

    upper = sum(1 for c in email if c.isupper())

    if upper > 30:
        score += 10
        reasons.append("Excessive capital letters")

    # ---------------- Clamp Score ----------------

    score = min(score, 100)

    # ---------------- Risk ----------------

    if score >= 70:
        risk = "HIGH"

    elif score >= 40:
        risk = "MEDIUM"

    else:
        risk = "LOW"

    return {
        "score": score,
        "risk": risk,
        "reasons": reasons
    }