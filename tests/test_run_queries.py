import sqlite3
from src.run_queries import run_queries

def test_run_queries_returns_one_result_per_query(tmp_path):
    db_path = tmp_path / "small.db"
    conn = sqlite3.connect(db_path)
    conn.execute("CREATE TABLE expenses (category TEXT, amount REAL)")
    conn.execute("INSERT INTO expenses VALUES ('food', 100.0)")
    conn.execute("INSERT INTO expenses VALUES ('food', 50.0)")
    conn.commit()
    conn.close()
    sql_path = tmp_path / "q.sql"
    sql_path.write_text("SELECT COUNT(*) FROM expenses;\nSELECT SUM(amount) FROM expenses;\n")
    results = run_queries(db_path, sql_path)
    assert len(results) == 2
    assert results[0] == [(2,)]
    assert results[1] == [(150.0,)]