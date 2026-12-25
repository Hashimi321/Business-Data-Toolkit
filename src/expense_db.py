import sqlite3
import pandas as pd
from src.cleaning import load_expenses, split_bad_amounts

def total_for(db_path, category, start, end):
    conn = sqlite3.connect(db_path)
    row = conn.execute(
        "SELECT SUM(amount) FROM expenses WHERE category = ? AND date >= ? AND date < ?",
        (category, start, end),
    ).fetchone()
    conn.close()
    return row[0] or 0.0


def load(csv_path, db_path):
    df = load_expenses(csv_path)
    good, bad = split_bad_amounts(df)
    good = good[["date", "merchant", "amount", "category"]]
    conn = sqlite3.connect(db_path)
    good.to_sql("expenses", conn, if_exists="replace", index=False)
    conn.close()
    return len(good)
    
