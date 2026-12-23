import sqlite3

def add_categories(db_path):
    conn = sqlite3.connect(db_path)
    conn.execute("DROP TABLE IF EXISTS categories")
    conn.execute("CREATE TABLE categories (category TEXT, kind TEXT)")
    rows = [("food", "essential"), ("transport", "essential"), ("shopping", "lifestyle"), ("entertainment", "lifestyle")]
    conn.executemany("INSERT INTO categories VALUES (?, ?)", rows)
    conn.commit()
    conn.close()
    return len(rows)

if __name__ == "__main__":
    count = add_categories("data/expenses.db")
    print(f"{count} rows saved to categories table")