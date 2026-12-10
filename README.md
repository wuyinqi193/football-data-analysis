Premier League Football Data Analysis

A Python-based football analytics project using Pandas and Matplotlib to explore team performance, attacking efficiency, defensive strength and Expected Goals (xG) in the English Premier League.

1. Project Overview

Football is more than just scoring goals. Behind every match, a large amount of statistical information can help us understand team performance, attacking strategies, defensive effectiveness and match outcomes.

This project applies Python and data analysis techniques to explore English Premier League match data and identify meaningful patterns in team performance.

Rather than focusing solely on traditional league standings, the project incorporates additional performance indicators, including shot accuracy, goals per match, Expected Goals (xG), Expected Goals Against (xGA) and Expected Goal Difference (xGD).

By combining statistical analysis and data visualization, the project aims to provide a more comprehensive understanding of football performance and demonstrate how data can support football-related analysis.

2. Research Questions

This project is designed to investigate the following questions:

Which teams demonstrate the strongest overall performance?

Which teams are the most effective in converting attacking opportunities into goals?

Which teams create the highest quality scoring opportunities?

Which teams demonstrate the strongest defensive performance?

How do actual goals compare with Expected Goals (xG)?

What can Expected Goal Difference (xGD) reveal about team performance beyond traditional league standings?

Further analysis will explore the relationship between home advantage, match outcomes, attacking statistics and league points.

3. Dataset

The project uses English Premier League match data from the 2025/26 season.

Data Source: Football-Data.co.uk

The current dataset contains:

110 football matches.

20 Premier League teams.

114 available data columns.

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

The original dataset also contains additional match statistics and betting-related variables.

Only the relevant variables are selected for the current analysis.

4. Technologies and Tools

The project uses the following technologies:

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
│   └── xgd_ranking.png
│
├── load_data.py
├── clean_data.py
├── standings.py
├── metrics.py
├── xg_analysis.py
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

visualize.py

Generates data visualizations using Matplotlib.

main.py

Integrates all modules into a single analysis pipeline.

6. Data Analysis and Methodology

The analysis consists of several main components.

6.1 Data Cleaning and Preprocessing

The original CSV dataset is loaded and prepared using Pandas.

Key procedures include:

Inspecting the dataset structure and column names.

Checking and converting numerical variables.

Handling missing numerical values in the xG analysis.

Preparing the relevant variables for statistical calculations.

6.2 Premier League Standings

The program automatically calculates the league table based on match results.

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

6.3 Team Performance Metrics

Two additional indicators are calculated to evaluate attacking performance.

Shot Accuracy

Measures the proportion of total shots that are on target.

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

The project uses the xG values available in the original dataset to investigate attacking and defensive performance.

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

Together, these indicators provide a deeper perspective on attacking efficiency and defensive performance beyond actual match results.

7. Data Visualization

The project currently generates three main visualizations.

7.1 Premier League Goals by Team

File: charts/team_goals.png

Displays the total goals scored by each team, allowing comparisons of attacking output.

7.2 Actual Goals vs Expected Goals

File: charts/actual_vs_xg.png

Compares actual goals with Expected Goals for each team.

This visualization helps identify teams that have scored above or below their expected scoring output.

7.3 Expected Goal Difference Ranking

File: charts/xgd_ranking.png

Ranks teams according to their Expected Goal Difference (xGD).

Positive and negative values illustrate differences between the expected goals created and conceded by each team.

8. Key Findings and Preliminary Observations

Based on the current dataset of 110 matches, several interesting observations can be identified.

Manchester City records the highest xGD (+9.02), indicating a strong balance between creating scoring opportunities and limiting opponents.

Arsenal has the lowest xGA (9.29), suggesting strong defensive performance in the current sample.

Brighton records the highest actual goals total (26) and the highest goals per match (2.36).

Chelsea achieves the highest shot accuracy (40.00%) among the teams in the current dataset.

Brighton and Chelsea both score considerably more goals than their respective xG values, indicating above-expected scoring output during the observed matches.

These observations are descriptive and reflect the current sample only. They should not be interpreted as definitive measures of long-term team quality.

9. Limitations

Several limitations should be considered when interpreting the results:

The current dataset contains only 110 matches and does not represent a complete Premier League season.

Expected Goals values depend on the estimates provided by the original data source.

Team-level aggregate statistics do not capture all individual player contributions or tactical differences.

Statistical relationships do not necessarily imply causal relationships.

Factors such as injuries, player availability, tactical changes and opposition strength are not fully captured by the current analysis.

10. Future Improvements

Several extensions could further develop this project.

Short-term Improvements

Expand the dataset to cover a complete Premier League season.

Analyse home and away performance separately.

Investigate the relationship between goals scored, shots and league points.

Introduce correlation analysis to explore relationships between performance indicators.

Improve the visual presentation of existing statistical charts.

Long-term Developments

Introduce individual player performance analysis.

Compare team performance across multiple Premier League seasons.

Develop machine learning models for match outcome prediction.

Build an interactive football analytics dashboard using Streamlit.

Incorporate spatial football data to investigate player positioning, movement patterns and team tactics.

11. Installation and Usage

Step 1: Clone the Repository

git clone <your-github-repository-url>

Step 2: Navigate to the Project Directory

cd football-data-analysis

Step 3: Install Dependencies

pip install -r requirements.txt

Step 4: Prepare the Dataset

Place the match dataset inside the data/ directory and name it:

matches.csv

Step 5: Run the Analysis

python main.py

The program automatically:

Loads the match dataset.

Cleans and prepares the data.

Calculates Premier League standings.

Computes team performance metrics.

Performs Expected Goals analysis.

Generates three visualization charts.

The resulting charts are saved in the charts/ directory.

12. Author

Personal Data Science Project

Developed as part of an ongoing learning journey in Artificial Intelligence, Data Science and Football Analytics.

Technical Skills: Python | Pandas | Data Analysis | Statistics | Matplotlib | Data Visualization

Project Version: 1.0

Development Status: Core Analysis and Visualization Completed