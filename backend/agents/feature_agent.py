def generate_features(df):
    df = df.sort_values(by=["user", "time"])

    df["time_diff"] = df.groupby("user")["time"].diff().fillna(0)

    df["login_count"] = df.groupby("user")["user"].transform("count")
    df["unique_pc"] = df.groupby("user")["computer"].transform("nunique")

    return df