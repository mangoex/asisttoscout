def score_lead(intent_level: str, urgency: bool, has_company: bool, has_author: bool) -> int:
    score = 0
    score += {"high": 60, "medium": 35, "low": 10, "none": 0}[intent_level]
    if urgency:
        score += 20
    if has_company:
        score += 10
    if has_author:
        score += 10
    return min(score, 100)
