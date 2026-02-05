def calculate_risk(flags):
    score = 0

    if "WEEKEND" in flags:
        score += 20
    if "DUPLICATE" in flags:
        score += 40
    if "SPLIT" in flags:
        score += 30

    return min(score, 100)
