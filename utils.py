import re

SUSPICIOUS_KEYWORDS = [
    "verify",
    "password",
    "bank",
    "urgent",
    "otp",
    "click",
    "account",
    "login",
    "winner",
    "gift",
    "limited",
    "offer",
    "security",
    "payment",
    "invoice",
    "claim",
    "update",
    "confirm",
    "reward",
    "free"
]


def find_keywords(email):
    email = email.lower()

    found = []

    for word in SUSPICIOUS_KEYWORDS:
        if word in email:
            found.append(word)

    return found


def count_links(email):
    return len(re.findall(r"http[s]?://|www\.", email))


def count_emails(email):
    return len(re.findall(r"\S+@\S+", email))


def count_phone_numbers(email):
    return len(re.findall(r"\d{10,}", email))


def uppercase_percentage(email):

    if len(email) == 0:
        return 0

    upper = sum(1 for c in email if c.isupper())

    return round((upper / len(email)) * 100, 2)