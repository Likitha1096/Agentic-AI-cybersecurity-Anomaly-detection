def build_features(df):
    grouped = df.groupby("user")

    features = grouped.agg({
        "computer": ["count", "nunique"],
        "hour": "nunique"
    })

    features.columns = ["count", "unique_computers", "active_hours"]

    night = df[df["hour"] < 5].groupby("user")["computer"].count()
    features["night_activity"] = night
    features["night_activity"] = features["night_activity"].fillna(0)

    return features