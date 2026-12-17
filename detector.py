import re

SCAM_RULES = {
    "Phishing": {
        "password": 3,
        "verify": 2,
        "login": 2,
        "credentials": 3
    },

    "Banking Scam": {
        "bank": 1,
        "account": 1,
        "otp": 3,
        "debit": 2,
        "credit": 2
    },

    "Lottery Scam": {
        "winner": 2,
        "prize": 2,
        "lottery": 2,
        "claim": 1
    },

    "Urgency Tactics": {
        "urgent": 2,
        "immediately": 2,
        "blocked": 2,
        "suspended": 2
    },

    "Financial Scam": {
        "profit": 2,
        "returns": 2,
        "investment": 1,
        "guaranteed": 3
    }
}


def analyze_message(message):

    detected_keywords = []
    detected_categories = []
    score = 0

    for category, keywords in SCAM_RULES.items():

        category_detected = False

        for keyword, weight in keywords.items():

            pattern = r"\b" + re.escape(keyword) + r"\b"

            if re.search(pattern, message, re.IGNORECASE):

                detected_keywords.append({
                    "keyword": keyword,
                    "category": category,
                    "weight": weight
                })

                score += weight
                category_detected = True

        if category_detected:
            detected_categories.append(category)

    if score == 0:
        risk_level = "LOW"

    elif score <= 3:
        risk_level = "MEDIUM"

    else:
        risk_level = "HIGH"

    return {
        "score": score,
        "risk_level": risk_level,
        "detected_keywords": detected_keywords,
        "detected_categories": detected_categories
    }