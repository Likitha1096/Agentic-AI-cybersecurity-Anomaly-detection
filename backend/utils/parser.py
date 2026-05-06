import pandas as pd

def parse_file(file):
    df = pd.read_csv(file, names=["time", "user", "computer"])
    df["time"] = df["time"].astype(int)
    return df