# This script reads expense data from a messy CSV file, filters out the invalid rows, and saves the clean data into a SQLite database
import sqlite3
from src.cleaning import load_expenses, split_bad_amounts


# Defines a reusable function named load_to_db that takes two file locations: where to get the raw CSV (csv_path) and where to save the database (db_path)
def load_to_db(csv_path, db_path):
    df = load_expenses(csv_path)
    good, bad = split_bad_amounts(df)
    good = good[["date", "merchant", "amount", "category"]]
    conn = sqlite3.connect(db_path)
    good.to_sql("expenses", conn, if_exists="replace", index=False)
    conn.close()
    return len(good)

if __name__ == "__main__":
    count = load_to_db("data/messy_sample.csv", "data/expenses.db")
    print(f"{count} rows saved to data/expenses.db")