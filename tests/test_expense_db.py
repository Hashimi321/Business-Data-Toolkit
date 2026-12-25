import sqlite3
from src.expense_db import total_for

def make_db(path):
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE expenses (date TEXT, merchant TEXT, amount REAL, category TEXT)")
    conn.execute("INSERT INTO expenses VALUES ('2026-11-10 00:00:00', 'A', 100.0, 'food')")
    conn.execute("INSERT INTO expenses VALUES ('2026-11-20 00:00:00', 'B', 50.0, 'food')")
    conn.execute("INSERT INTO expenses VALUES ('2026-11-20 00:00:00', 'C', 70.0, 'transport')")
    conn.execute("INSERT INTO expenses VALUES ('2026-12-05 00:00:00', 'D', 30.0, 'food')")
    conn.commit()
    conn.close()

def test_total_for_filters_category_and_dates(tmp_path):
    db_path = tmp_path / "small.db"
    make_db(db_path)
    assert total_for(db_path, "food", "2026-11-15", "2026-12-01") == 50.0
    assert total_for(db_path, "food", "2026-11-01", "2026-12-01") == 150.0
    assert total_for(db_path, "rent", "2026-11-01", "2026-12-01") == 0.0