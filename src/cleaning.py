import pandas as pd

def load_expenses(path):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    df["amount"] = df["amount"].str.replace(",", "")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df["category"] = df["category"].str.strip().str.lower()
    df = df.drop_duplicates()
    return df

def split_bad_amounts(df):
    bad = df[df["amount"].isna()]
    good = df[df["amount"].notna()]
    return good, bad

def totals_by_category(df):
    return df.groupby("category")["amount"].sum()

def save_report(totals, path):
    totals.to_csv(path, header=["total"])

def save_bad_rows(bad, path):
    bad.to_csv(path, index=False)