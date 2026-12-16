import pandas as pd
import sys

def load_expenses(path):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    df["original_amount"] = df["amount"]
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


def run_pipeline(input_path, report_path, bad_rows_path):
    df = load_expenses(input_path)
    good, bad = split_bad_amounts(df)
    save_report(totals_by_category(good), report_path)
    save_bad_rows(bad, bad_rows_path)
    return len(good), len(bad) 

if __name__ == "__main__":
        if len(sys.argv) != 4:
            print("Usage: python -m src.cleaning INPUT.csv REPORT.csv BAD_ROWS.csv")
            sys.exit(1)
        input_path = sys.argv[1]
        report_path = sys.argv[2]
        bad_rows_path = sys.argv[3]
        good, bad = run_pipeline(input_path, report_path, bad_rows_path)
        print(f"{good} good rows, {bad} bad rows")