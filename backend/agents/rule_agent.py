
def rule_based_flags(df):
    flags = []

    for _, row in df.iterrows():
        if row["time_diff"] == 0 and row["unique_pc"] > 1:
            flags.append("MULTI_SYSTEM_ACCESS")
        elif row["time_diff"] < 1:
            flags.append("RAPID_LOGIN")
        else:
            flags.append("NORMAL")

    return flags