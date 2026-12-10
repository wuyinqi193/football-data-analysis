
from load_data import load_matches
from clean_data import clean_matches
from standings import calculate_standings
from xg_analysis import calculate_team_xg
from visualize import (plot_team_goals, plot_actual_vs_xg, plot_xgd, plot_goals_conceded, plot_clean_sheets)
from metrics import (calculate_shot_accuracy, calculate_goals_per_match)
from defensive_analysis import calculate_defensive_stats

def main():
    print("Loading match data...")
    df=load_matches("data/matches.csv")
    print("Data loaded successfully!")
    print("Data shape:", df.shape)

    print("\nCleaning data...")
    df = clean_matches(df)
    print("Data cleaned successfully!")

    print("\nPremier League Standings:")
    standings=calculate_standings(df)
    print(standings.to_string(index=False))

    print("\nTeam Performance Metrics:")

    home_stats = df.groupby("HomeTeam").agg(
        Goals=("FTHG", "sum"),
        Shots=("HS", "sum"),
        Shots_on_Target=("HST", "sum"),
        Matches=("FTHG", "count")
    )

    away_stats = df.groupby("AwayTeam").agg(
        Goals=("FTAG", "sum"),
        Shots=("AS", "sum"),
        Shots_on_Target=("AST", "sum"),
        Matches=("FTAG", "count")
    )

    team_stats = home_stats.add(
        away_stats,
        fill_value=0
    )

    team_stats["Shot_Accuracy"] = team_stats.apply(
        lambda row: calculate_shot_accuracy(
            row["Shots_on_Target"],
            row["Shots"]
        ),
        axis=1
    )

    team_stats["Goals_per_Match"] = team_stats.apply(
        lambda row: calculate_goals_per_match(
            row["Goals"],
            row["Matches"]
        ),
        axis=1
    )

    print(team_stats.round(2).to_string())

    
    print("\nCalculating team goals...")
    home_goals = df.groupby("HomeTeam")["FTHG"].sum()
    away_goals = df.groupby("AwayTeam")["FTAG"].sum()
    team_goals = home_goals.add(
        away_goals,
        fill_value=0
    )
    print("Team goals calculated successfully!")

    print("\nDefensive Performance Analysis:")
    defensive_table=calculate_defensive_stats(df)
    print(defensive_table.to_string(index=False))

    print("\nExpected Goals Analysis:")
    xg_table=calculate_team_xg(df)
    print(xg_table.to_string(index=False))

    print("\nGenerating charts...")
    plot_team_goals(team_goals)
    plot_actual_vs_xg(xg_table)
    plot_xgd(xg_table)
    plot_goals_conceded(defensive_table)
    plot_clean_sheets(defensive_table)
    print("\nAll analyses completed successfully!")
    print("Charts saved in the charts folder.")

if __name__=="__main__":
    main()