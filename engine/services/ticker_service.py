
from pathlib import Path
import pandas as pd

CSV_FILE = Path("data/idx_tickers.csv")

def load_tickers():
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"{CSV_FILE} not found")

    df = pd.read_csv(CSV_FILE)

    if "Kode" in df.columns:
        col = "Kode"
    elif "ticker" in df.columns:
        col = "ticker"
    else:
        raise Exception("Column Kode/ticker not found")

    return (
        df[col]
        .dropna()
        .astype(str)
        .str.strip()
        .str.upper()
        .tolist()
    )
