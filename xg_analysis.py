
import pandas as pd


def calculate_team_xg(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.strip("'\"")
    required_columns = [
        "HomeTeam", "AwayTeam",
        "FTHG", "FTAG",
        "HxG", "AxG"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")
    numeric_columns = [
        "FTHG", "FTAG", "HxG", "AxG"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    df = df.dropna(subset=numeric_columns)

    home = pd.DataFrame({
        "Team": df["HomeTeam"],
        "Goals": df["FTHG"],
        "xG": df["HxG"],
        "xGA": df["AxG"]
    })

    away = pd.DataFrame({
        "Team": df["AwayTeam"],
        "Goals": df["FTAG"],
        "xG": df["AxG"],
        "xGA": df["HxG"]
    })

    all_teams = pd.concat(
        [home, away],
        ignore_index=True
    )

    summary = all_teams.groupby("Team").agg(
        MP=("Goals", "count"),
        Goals=("Goals", "sum"),
        xG=("xG", "sum"),
        xGA=("xGA", "sum")
    ).reset_index()

    summary["xG_per_match"] = (
        summary["xG"] / summary["MP"]
    )

    summary["xGA_per_match"] = (
        summary["xGA"] / summary["MP"]
    )

    summary["xGD"] = (
        summary["xG"] - summary["xGA"]
    )

    summary["Goals_minus_xG"] = (
        summary["Goals"] - summary["xG"]
    )

    summary = summary.sort_values(
        by="xG",
        ascending=False
    )

    numerical_columns = [
        "xG", "xGA",
        "xG_per_match",
        "xGA_per_match",
        "xGD",
        "Goals_minus_xG"
    ]

    summary[numerical_columns] = (
        summary[numerical_columns].round(2)
    )
    return summary



                