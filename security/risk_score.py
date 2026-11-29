
def calculate_risk_score(prompt_threats, suspicious_findings):

    score = 0

    score += len(prompt_threats) * 40
    score += len(suspicious_findings) * 15

    score = min(score, 100)

    if score >= 70:
        level = "HIGH"
    elif score >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "score": score,
        "level": level
    }
