
import pandas as pd
def load_matches(filepath):
    df = pd.read_csv(
        filepath,
        sep="\t",
        encoding="utf-8-sig"
    )

    df.columns = df.columns.str.strip()
    return df
   