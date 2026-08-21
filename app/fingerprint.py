import time
from collections import defaultdict

user_history = defaultdict(list)


def extract_features(payload: dict) -> dict:
    try:
        entity = payload["payload"]["payment"]["entity"]
        email = entity.get("email", "unknown")
        amount = entity.get("amount", 0)
        currency = entity.get("currency", "INR")
        payment_id = entity.get("id", "unknown")
    except (KeyError, TypeError):
        email, amount, currency, payment_id = "unknown", 0, "INR", "unknown"

    return {
        "email": email,
        "amount": amount,
        "currency": currency,
        "payment_id": payment_id,
        "timestamp": time.time()
    }


def build_fingerprint(features: dict) -> dict:
    email = features["email"]
    now = features["timestamp"]

    history = user_history[email]

    recent_txns = [t for t in history if now - t["timestamp"] <= 60]
    velocity = len(recent_txns)

    if history:
        avg_amount = sum(t["amount"] for t in history) / len(history)
        amount_deviation = abs(features["amount"] - avg_amount) / (avg_amount + 1)
    else:
        avg_amount = features["amount"]
        amount_deviation = 0.0

    fingerprint = {
        "email": email,
        "velocity": velocity,
        "avg_amount": avg_amount,
        "amount_deviation": round(amount_deviation, 3),
        "current_amount": features["amount"],
        "total_past_txns": len(history)
    }

    user_history[email].append(features)

    return fingerprint