Premier League Football Data Analysis

A Python-based football analytics project using Pandas and Matplotlib to analyse Premier League team performance, attacking efficiency, defensive strength and Expected Goals (xG).

1. Project Overview

Football is more than just scoring goals. Behind every match, a large amount of statistical information can help us understand team performance, attacking strategies, defensive effectiveness and match outcomes.

This project applies Python and data analysis techniques to explore English Premier League match data from the 2026/27 season.

Rather than focusing solely on traditional league standings, the project incorporates a wider range of performance indicators, including shot accuracy, goals per match, Expected Goals (xG), Expected Goals Against (xGA), Expected Goal Difference (xGD), goals conceded and clean sheets.

By combining statistical analysis and data visualization, this project aims to provide a more comprehensive understanding of football performance and investigate the relationship between attacking and defensive effectiveness.

2. Research Questions

This project focuses on the following research questions:

Which teams demonstrate the strongest overall performance?

Which teams are the most effective in their attacking performance?

Which teams create the highest quality scoring opportunities?

Which teams demonstrate the strongest defensive performance?

How do actual goals compare with Expected Goals (xG)?

How do goals conceded and clean sheets reflect defensive strength?

What can Expected Goal Difference (xGD) reveal about team performance beyond traditional league standings?

Further analysis will explore the relationships between attacking statistics, defensive indicators and league performance.

3. Dataset

The project uses English Premier League match data from the 2026/27 season.

Data Source: Football-Data.co.uk

The dataset contains match results, team statistics, shooting information and Expected Goals data.

Key Variables

Variable

Description

Date

Match date

HomeTeam

Home team

AwayTeam

Away team

FTHG

Full-time home goals

FTAG

Full-time away goals

FTR

Full-time result

HS

Home shots

AS

Away shots

HST

Home shots on target

AST

Away shots on target

HxG

Home Expected Goals

AxG

Away Expected Goals

Additional variables are available in the original dataset and may be incorporated into future analysis.

Data Coverage: 2026/27 Premier League season.

Last Updated: Based on the latest match date available in the downloaded dataset.

4. Technologies and Tools

Technology

Purpose

Python

Main programming language

Pandas

Data cleaning, manipulation and statistical analysis

Matplotlib

Data visualization

CSV

Match data storage

Git

Version control

GitHub

Project management and code sharing

5. Project Structure

football-data-analysis/
│
├── data/
│   └── matches.csv
│
├── charts/
│   ├── team_goals.png
│   ├── actual_vs_xg.png
│   ├── xgd_ranking.png
│   ├── goals_conceded_ranking.png
│   └── clean_sheets_ranking.png
│
├── load_data.py
├── clean_data.py
├── standings.py
├── metrics.py
├── xg_analysis.py
├── defensive_analysis.py
├── visualize.py
├── main.py
│
├── README.md
├── requirements.txt
└── .gitignore

Python Modules

File

Description

load_data.py

Loads match data from the CSV dataset.

clean_data.py

Cleans and prepares match data for analysis.

standings.py

Calculates Premier League standings.

metrics.py

Calculates shot accuracy and goals per match.

xg_analysis.py

Performs team-level Expected Goals analysis.

defensive_analysis.py

Calculates defensive performance indicators, including goals conceded, clean sheets and xGA.

visualize.py

Generates statistical charts using Matplotlib.

main.py

Integrates all modules and runs the complete analysis pipeline.

6. Data Analysis and Methodology

The project is divided into four main analytical components.

6.1 Data Cleaning and Preprocessing

The original CSV dataset is loaded and prepared using Pandas.

Key procedures include:

Inspecting dataset structure and column names.

Checking numerical data types.

Handling missing values in relevant statistical variables.

Preparing match statistics for further analysis.

6.2 Premier League Standings

The program automatically calculates league standings based on match results.

The standings include:

Indicator

Description

MP

Matches Played

W

Wins

D

Draws

L

Losses

GF

Goals For

GA

Goals Against

Pts

Total Points

GD

Goal Difference

This provides a traditional measure of overall team performance.

6.3 Attacking Performance Analysis

Several indicators are calculated to evaluate attacking performance.

Shot Accuracy

Measures the percentage of total shots that are on target.

[
Shot\ Accuracy =
\frac{Shots\ on\ Target}{Total\ Shots}\times100
]

Goals per Match

Measures the average number of goals scored per match.

[
Goals\ per\ Match =
\frac{Total\ Goals}{Matches\ Played}
]

These indicators help compare shooting accuracy and attacking output across teams.

6.4 Expected Goals (xG) Analysis

Expected Goals (xG) is used to evaluate the quality of scoring opportunities created by a team.

The project uses the xG values provided in the original dataset to analyse attacking and defensive performance.

The following indicators are calculated:

Indicator

Description

xG

Total Expected Goals

xGA

Total Expected Goals Against

xG per Match

Average Expected Goals per match

xGA per Match

Average Expected Goals Against per match

xGD

Expected Goal Difference

Goals minus xG

Difference between actual goals and Expected Goals

Expected Goal Difference (xGD)

[
xGD=xG-xGA
]

A positive xGD indicates that a team has generated more expected goals than its opponents, while a negative xGD indicates the opposite.

Goals minus xG

[
Goals\ minus\ xG=Actual\ Goals-xG
]

A positive value indicates that a team has scored more goals than expected, while a negative value indicates that it has scored fewer goals than expected.

These indicators provide a deeper perspective on attacking output and the quality of scoring opportunities.

6.5 Defensive Performance Analysis

A dedicated defensive analysis module evaluates how effectively teams prevent opponents from scoring.

The project calculates the following indicators:

Indicator

Description

Goals Conceded

Total goals conceded

Shots Faced

Total shots faced from opponents

Shots on Target Faced

Total opponent shots on target

Clean Sheets

Number of matches without conceding a goal

GA per Match

Average goals conceded per match

Clean Sheet Rate

Percentage of matches without conceding

xGA

Total Expected Goals Against

xGA per Match

Average Expected Goals Against per match

Goals Conceded minus xGA

Difference between actual and expected goals conceded

Goals Conceded per Match

[
GA\ per\ Match =
\frac{Goals\ Conceded}{Matches\ Played}
]

Clean Sheet Rate

[
Clean\ Sheet\ Rate =
\frac{Clean\ Sheets}{Matches\ Played}\times100
]

Goals Conceded minus xGA

[
Goals\ Conceded\ minus\ xGA=GA-xGA
]

A positive value indicates that a team has conceded more goals than expected, while a negative value indicates that it has conceded fewer goals than expected.

Combining actual defensive outcomes with xGA provides a more comprehensive perspective on defensive performance.

7. Data Visualization

The project currently generates five visualizations using Matplotlib.

7.1 Goals Scored by Team

File: charts/team_goals.png

Displays the total goals scored by each team, allowing comparisons of attacking output across the league.

7.2 Actual Goals vs Expected Goals

File: charts/actual_vs_xg.png

Compares actual goals with Expected Goals for each team.

This visualization helps identify teams that have scored above or below their expected scoring output.

7.3 Expected Goal Difference Ranking

File: charts/xgd_ranking.png

Ranks teams according to their Expected Goal Difference (xGD).

Positive and negative values illustrate differences between the expected goals created and conceded by each team.

7.4 Goals Conceded Ranking

File: charts/goals_conceded_ranking.png

Ranks teams according to their total goals conceded.

Teams with fewer goals conceded are positioned higher, providing a straightforward comparison of defensive results.

7.5 Clean Sheets Ranking

File: charts/clean_sheets_ranking.png

Compares the number of clean sheets achieved by each team.

This visualization highlights teams that have been more successful in preventing opponents from scoring.

8. Key Findings

The project generates team-level statistics that can be used to identify differences in attacking and defensive performance.

The analysis focuses on several important areas:

Attacking Performance: Comparing goals scored, shot accuracy and Expected Goals.

Defensive Performance: Evaluating goals conceded, clean sheets and Expected Goals Against.

Overall Performance: Comparing traditional league standings with advanced performance indicators.

Actual vs Expected Performance: Identifying differences between actual match outcomes and expected scoring opportunities.

Specific statistical findings will be updated as the 2026/27 season progresses and new match data becomes available.

9. Limitations

Several limitations should be considered when interpreting the results:

The analysis is based on the matches available in the downloaded dataset and does not necessarily represent a complete season.

Expected Goals values depend on the estimates provided by the original data source.

Team-level aggregate statistics do not capture all individual player contributions or tactical differences.

Statistical relationships do not necessarily imply causal relationships.

Factors such as injuries, player availability, tactical changes and opposition strength are not fully captured by the current analysis.

Defensive indicators such as clean sheets and goals conceded do not independently measure every aspect of defensive quality.

10. Future Improvements

Several extensions could further develop this project.

Short-term Improvements

Continue updating the dataset as new Premier League matches become available.

Analyse home and away performance separately.

Investigate relationships between goals, shots, defensive statistics and league points.

Introduce correlation analysis to explore relationships between performance indicators.

Improve the visual presentation of statistical charts.

Long-term Developments

Introduce individual player performance analysis.

Compare team performance across multiple Premier League seasons.

Develop machine learning models for match outcome prediction.

Build an interactive football analytics dashboard using Streamlit.

Incorporate spatial football data to investigate player positioning, movement patterns and team tactics.

11. Installation and Usage

Step 1: Clone the Repository

git clone https://github.com/wuyinqi193/football-data-analysis.git

Step 2: Navigate to the Project Directory

cd football-data-analysis

Step 3: Install Dependencies

pip install -r requirements.txt

Step 4: Prepare the Dataset

Place the Premier League CSV dataset inside the data/ directory and name it:

matches.csv

The dataset should contain the relevant match results and statistical variables required by the analysis modules.

Step 5: Run the Analysis

python main.py

The program automatically:

Loads the match dataset.

Cleans and prepares the data.

Calculates Premier League standings.

Computes team attacking performance metrics.

Performs Expected Goals analysis.

Calculates defensive performance indicators.

Generates five visualization charts.

The resulting charts are saved in the charts/ directory.

12. Author

Personal Data Science Project

Developed as part of an ongoing learning journey in Artificial Intelligence, Data Science and Football Analytics.

Technical Skills: Python | Pandas | Statistics | Data Analysis | Matplotlib | Data Visualization

Project: Premier League Football Data Analysis

Version: 2.0

Season: 2026/27

Development Status: Core Analysis and Visualization Completed