
import pandas as pd
def clean_matches(df):
    df=df.copy()
    df.columns = df.columns.str.strip()
    df=df.drop_duplicates()
    
    df = df.dropna(subset=["HomeTeam", "AwayTeam", "FTHG", "FTAG"])

    return df