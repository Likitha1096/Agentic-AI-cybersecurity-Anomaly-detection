def investigate(user, row):
    score = float(row["score"])
    risk_score = round(1 - score, 2)

    reasons = []

    if row["night_activity"] > 5:
        reasons.append("High night-time activity")

    if row["active_hours"] > 10:
        reasons.append("Active across many hours")

    if row["unique_computers"] > 5:
        reasons.append("Accessing multiple systems")

    if not reasons:
        reasons.append("Minor deviation")

    return risk_score, ", ".join(reasons)