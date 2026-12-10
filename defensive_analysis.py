
import pandas as pd
def calculate_defensive_stats(df):
     required_columns = [
        "HomeTeam", "AwayTeam",
        "FTHG", "FTAG",
        "HS", "AS",
        "HST", "AST",
        "HxG", "AxG"
    ]

     df = df.copy()
     df.columns = df.columns.str.strip()

     for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

     numeric_columns = [
        "FTHG", "FTAG", "HS", "AS",
        "HST", "AST", "HxG", "AxG"
    ]

     for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

     home = pd.DataFrame({
        "Team": df["HomeTeam"],
        "GA": df["FTAG"],
        "Shots_Faced": df["AS"],
        "Shots_on_Target_Faced": df["AST"],
        "xGA": df["AxG"],
        "Clean_Sheet": (df["FTAG"] == 0).astype(int)
    })

     away = pd.DataFrame({
        "Team": df["AwayTeam"],
        "GA": df["FTHG"],
        "Shots_Faced": df["HS"],
        "Shots_on_Target_Faced": df["HST"],
        "xGA": df["HxG"],
        "Clean_Sheet": (df["FTHG"] == 0).astype(int)
    })

     all_teams = pd.concat(
        [home, away],
        ignore_index=True
    )

     summary = all_teams.groupby("Team").agg(
        MP=("GA", "count"),
        Goals_Conceded=("GA", "sum"),
        Shots_Faced=("Shots_Faced", "sum"),
        Shots_on_Target_Faced=(
            "Shots_on_Target_Faced", "sum"
        ),
        xGA=("xGA", "sum"),
        Clean_Sheets=("Clean_Sheet", "sum")
    ).reset_index()

     summary["GA_per_Match"] = (
        summary["Goals_Conceded"] / summary["MP"]
    )

     summary["Clean_Sheet_Rate"] = (
        summary["Clean_Sheets"] / summary["MP"] * 100
    )

     summary["xGA_per_Match"] = (
        summary["xGA"] / summary["MP"]
    )

     summary["Goals_Conceded_minus_xGA"] = (
        summary["Goals_Conceded"] - summary["xGA"]
    )

     summary = summary.sort_values(
        by="Goals_Conceded",
        ascending=True
    )

     numeric_columns = [
        "xGA",
        "GA_per_Match",
        "Clean_Sheet_Rate",
        "xGA_per_Match",
        "Goals_Conceded_minus_xGA"
    ]

     summary[numeric_columns] = (
        summary[numeric_columns].round(2)
    )

     return summary
