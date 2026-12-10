
import pandas as pd
def calculate_standings(df):

    teams = set(df["HomeTeam"]) | set(df["AwayTeam"])

    standings = {
        team: {
            "MP": 0, "W": 0, "D": 0, "L": 0,
            "GF": 0, "GA": 0, "Pts": 0
        }
        for team in teams
    }

    for _, match in df.iterrows():

        home = match["HomeTeam"]
        away = match["AwayTeam"]
        hg = int(match["FTHG"])
        ag = int(match["FTAG"])

        standings[home]["MP"] += 1
        standings[away]["MP"] += 1

        standings[home]["GF"] += hg
        standings[home]["GA"] += ag

        standings[away]["GF"] += ag
        standings[away]["GA"] += hg

        if hg > ag:
            standings[home]["W"] += 1
            standings[home]["Pts"] += 3
            standings[away]["L"] += 1

        elif hg < ag:
            standings[away]["W"] += 1
            standings[away]["Pts"] += 3
            standings[home]["L"] += 1

        else:
            standings[home]["D"] += 1
            standings[away]["D"] += 1
            standings[home]["Pts"] += 1
            standings[away]["Pts"] += 1

    for team in standings:
        standings[team]["GD"]=(
            standings[team]["GF"]-standings[team]["GA"]
        )
    table=pd.DataFrame.from_dict(standings,orient="index")
    table.index.name="Team"
    return(
        table.sort_values(
            by=["Pts","GD","GF"],
            ascending=False
        )
        .reset_index()
    )