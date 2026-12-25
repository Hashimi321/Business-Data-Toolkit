import sqlite3

def total_for(db_path, category, start, end):
    conn = sqlite3.connect(db_path)
    row = conn.execute(
        "SELECT SUM(amount) FROM expenses WHERE category = ? AND date >= ? AND date < ?",
        (category, start, end),
    ).fetchone()
    conn.close()
    return row[0] or 0.0
    
