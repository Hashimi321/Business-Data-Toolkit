import sqlite3
import pandas as pd
from src.cleaning import load_expenses, split_bad_amounts
import sys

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
    

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m src.expense_db load CSV DB | total DB CATEGORY START END")
    command = sys.argv[1]
    if command == "load" and len(sys.argv) == 4:
        count = load(sys.argv[2], sys.argv[3])
        print(f"{count} rows saved to {sys.argv[3]}")
    elif command == "total" and len(sys.argv) == 6:
        result = total_for(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
        print(f"Total for {sys.argv[3]}: {result}") 
    else:
        print("Usage: python -m src.expense_db load CSV DB | total DB CATEGORY START END")
        sys.exit(1)           
        sys.exit(1)    
