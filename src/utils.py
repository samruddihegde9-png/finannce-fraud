def fraud_reason(amount, time, location_score, merchant_score):

    reasons = []

    if amount > 5000:
        reasons.append("💰 High transaction amount")

    if location_score > 0.8:
        reasons.append("🌍 Transaction from unusual location")

    if merchant_score > 0.8:
        reasons.append("🏪 Merchant has high fraud risk")

    if time < 5:
        reasons.append("🌙 Transaction at unusual hour")

    if not reasons:
        reasons.append("Transaction pattern appears normal")

    return reasons