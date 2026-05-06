from agents.feature_agent import generate_features
from agents.ml_agent import MLAgent
from agents.rule_agent import rule_based_flags

class Orchestrator:
    def __init__(self):
        self.ml_agent = MLAgent()

    def process(self, df):
        df = generate_features(df)

        self.ml_agent.train(df)
        df["ml_anomaly"] = self.ml_agent.predict(df)

        df["rule_flag"] = rule_based_flags(df)

        df["final_anomaly"] = df.apply(
            lambda x: "ANOMALY" if x["ml_anomaly"] == -1 or x["rule_flag"] != "NORMAL" else "NORMAL",
            axis=1
        )

        return df