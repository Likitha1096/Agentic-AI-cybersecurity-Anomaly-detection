from sklearn.ensemble import IsolationForest

model = IsolationForest(contamination=0.05, random_state=42)

def run_ml(features):
    X = features[["count", "unique_computers", "active_hours", "night_activity"]]

    global model

    if not hasattr(model, "estimators_"):  # not trained
        model.fit(X)

    result = features.copy()
    result["anomaly"] = model.predict(X)
    result["score"] = model.decision_function(X)

    return result