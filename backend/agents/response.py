def respond(risk_score):
    if risk_score > 0.8:
        return "Block temporarily"
    elif risk_score > 0.6:
        return "Trigger MFA + alert admin"
    else:
        return "Monitor"