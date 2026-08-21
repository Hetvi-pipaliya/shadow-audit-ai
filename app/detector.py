def calculate_risk_score(fingerprint: dict) -> dict:
    score = 0.0
    reasons = []

    # High velocity = suspicious (many transactions in short time)
    if fingerprint["velocity"] >= 5:
        score += 0.5
        reasons.append("High transaction velocity")
    elif fingerprint["velocity"] >= 3:
        score += 0.25
        reasons.append("Moderate transaction velocity")

    # Large deviation from user's average amount = suspicious
    if fingerprint["amount_deviation"] >= 2.0:
        score += 0.4
        reasons.append("Amount far from user's normal pattern")
    elif fingerprint["amount_deviation"] >= 1.0:
        score += 0.2
        reasons.append("Amount moderately different from normal")

    # New user with a very high first transaction = mild risk
    if fingerprint["total_past_txns"] == 0 and fingerprint["current_amount"] > 100000:
        score += 0.2
        reasons.append("First-time high-value transaction")

    score = min(round(score, 2), 1.0)

    decision = "BLOCK" if score >= 0.6 else "REVIEW" if score >= 0.3 else "ALLOW"

    return {
        "risk_score": score,
        "decision": decision,
        "reasons": reasons
    }