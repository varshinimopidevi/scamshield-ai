import re
import joblib
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent / "spam_classifier.joblib"
classifier = joblib.load(MODEL_PATH)

SCAM_PATTERNS = {
    r"\b(share|send|provide|enter)\b.*\b(otp|password|pin|cvv)\b":
        "Requests sensitive credentials",

    r"\b(verify|confirm)\b.*\b(account|identity|password)\b":
        "Suspicious verification request",

    r"\baccount\b.*\b(suspended|blocked|deactivated)\b":
        "Account suspension warning",

    r"\b(won|winner|winning)\b.*\b(prize|lottery|cash)\b":
        "Unexpected prize or lottery",

    r"\b(bank details|bank credentials)\b":
        "Requests banking information",

    r"\b(urgent|immediately)\b.*\b(payment|transfer|money)\b":
        "Urgent financial request",

    r"\b(reply|send|share|provide|enter)\b.*\b(security code|three.digit code|cvv)\b":
        "Requests card security code",

    r"\b(disconnected|frozen|blocked|suspended)\b.*\b(pay|payment|bill)\b":
        "Threatening payment request",

    r"\b(pay|payment)\b.*\b(link|avoid disconnection)\b":
        "Suspicious payment link"
}


def analyze_news(text: str):
    normalized = text.lower().strip()

    # Step 1: Detect suspicious scam patterns
    for pattern, reason in SCAM_PATTERNS.items():
        if re.search(pattern, normalized):
            return {
                "prediction": "Scam",
                "confidence": None,
                "reason": reason,
                "method": "Rule"
            }

    # Step 2: Predict Safe or Spam using ML
    prediction = classifier.predict([normalized])[0]
    probabilities = classifier.predict_proba([normalized])[0]

    confidence = round(float(max(probabilities)) * 100, 2)

    # Step 3: Flag uncertain predictions
    if confidence < 60:
        return {
            "prediction": "Uncertain",
            "confidence": confidence,
            "reason": "Low model confidence. Manual review recommended.",
            "method": "ML Model"
        }

    return {
        "prediction": str(prediction),
        "confidence": confidence,
        "reason": "ML-based message classification",
        "method": "ML Model"
    }