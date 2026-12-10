
import matplotlib.pyplot as plt
import os
os.makedirs("charts",exist_ok=True)

def plot_team_goals(team_goals):
    team_goals=team_goals.sort_values()
    os.makedirs("charts", exist_ok=True)
    plt.figure(figsize=(12,6))
    team_goals.plot(kind="bar")
    plt.title("Premier League Goals by Team")
    plt.xlabel("Team")
    plt.ylabel("Total Goals")
    plt.tight_layout()
    plt.savefig("charts/team_goals.png")
    plt.close()

def plot_actual_vs_xg(summary):
    data=summary.sort_values(by="xG",ascending=True)
    teams=data["Team"]
    goals=data["Goals"]
    xg=data["xG"]
    positions=range(len(data))
    height=0.35
    plt.figure(figsize=(12,9))
    plt.barh([p - height / 2 for p in positions],
        goals,
        height=height,
        label="Actual Goals")
    plt.barh([p + height / 2 for p in positions],
        xg,
        height=height,
        label="Expected Goals (xG)"
    )
    plt.yticks(positions,teams)
    plt.title("Actual Goals vs Expected Goals")
    plt.xlabel("Goals")
    plt.ylabel("Team")
    plt.legend()

    plt.tight_layout()
    plt.savefig("charts/actual_vs_xg.png")
    plt.close()

def plot_xgd(summary):
    data=summary.sort_values(by="xGD",ascending=True)
    teams=data["Team"]
    xgd=data["xGD"]
    colors=["seagreen"if value>=0 else "indianred" for value in xgd]
    plt.figure(figsize=(12,9))
    plt.barh(teams,
        xgd,
        color=colors
    )
    plt.axvline(x=0,color="black",linewidth=0.8)
    plt.title("Expected Goals Difference (xGD)")
    plt.xlabel("Expected Goals Difference")
    plt.ylabel("Team")

    plt.tight_layout()
    plt.savefig("charts/xgd_ranking.png")
    plt.close()

def plot_goals_conceded(defensive_table):
    data = defensive_table.sort_values(
        by="Goals_Conceded",
        ascending=True
    )

    plt.figure(figsize=(12, 8))

    bars = plt.barh(
        data["Team"],
        data["Goals_Conceded"]
    )

    plt.gca().invert_yaxis()

    plt.title(
        "Premier League Goals Conceded Ranking",
        fontsize=16
    )

    plt.xlabel("Goals Conceded", fontsize=12)
    plt.ylabel("Team", fontsize=12)

    plt.bar_label(bars, padding=4)

    plt.tight_layout()

    plt.savefig(
        "charts/goals_conceded_ranking.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("Goals conceded chart saved successfully!")

def plot_clean_sheets(defensive_table):
     data = defensive_table.sort_values(
        by="Clean_Sheets",
        ascending=False
    )

     plt.figure(figsize=(12, 8))

     bars = plt.barh(
        data["Team"],
        data["Clean_Sheets"]
    )

     plt.gca().invert_yaxis()

     plt.title(
        "Premier League Clean Sheets Ranking",
        fontsize=16
    )

     plt.xlabel("Clean Sheets", fontsize=12)
     plt.ylabel("Team", fontsize=12)
 
     plt.bar_label(bars, padding=4)

     plt.tight_layout()

     plt.savefig(
        "charts/clean_sheets_ranking.png",
        dpi=300,
        bbox_inches="tight"
    )

     plt.close()


