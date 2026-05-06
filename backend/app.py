import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from agents.detection import build_features
from agents.ml_agent import run_ml
from agents.investigation import investigate
from agents.response import respond

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_PATH = "C:/Users/Likitha V/Downloads/lanl-auth-dataset-1-01/lanl-auth-dataset-1-01.txt"



@app.get("/anomalies")
def get_anomalies():
    import pandas as pd

    df = pd.read_csv(
        DATA_PATH,
        names=["time", "user", "computer"],
        nrows=5000,
        on_bad_lines="skip"
    )

    df["timestamp"] = pd.to_datetime(df["time"], unit="s")
    df["hour"] = df["timestamp"].dt.hour

    features = build_features(df)
    features = run_ml(features)

    # ⚡ vectorized processing
    features["risk_score"] = (1 - features["score"]).round(2)

    features["reason"] = "Normal behavior"

# Night activity
    features.loc[features["night_activity"] > 5, "reason"] = "High night-time activity"

# Many active hours
    features.loc[features["active_hours"] > 10, "reason"] = "Active across many hours"

# Multiple systems
    features.loc[features["unique_computers"] > 5, "reason"] = "Accessing multiple systems"

# Combine conditions (important)
    features.loc[
    (features["night_activity"] > 5) & (features["active_hours"] > 10),
    "reason"
    ] = "Night activity + unusual active hours"

    features.loc[
    (features["unique_computers"] > 5) & (features["active_hours"] > 10),
    "reason"
    ] = "Multiple systems + long activity window"

    features["status"] = "NORMAL"
    features.loc[(features["anomaly"] == -1), "status"] = "SUSPICIOUS"
    features.loc[(features["anomaly"] == -1) & (features["risk_score"] > 0.8), "status"] = "HIGH RISK"

    features["action"] = "Allow"
    features.loc[features["status"] == "SUSPICIOUS", "action"] = "Monitor"
    features.loc[features["status"] == "HIGH RISK", "action"] = "Block"

    return features.reset_index().head(100).to_dict(orient="records")