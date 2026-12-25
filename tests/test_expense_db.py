import sqlite3
import subprocess
import sys
from src.expense_db import total_for, load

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


def test_load_puts_only_good_rows_in_database(tmp_path):
    csv_path = tmp_path / "small.csv"
    csv_path.write_text("date,merchant,amount,category\n2026-11-01,Daraz,100,Food\n2026-11-02,Careem,abc,transport\n2026-11-03,Netflix,50.5,food\n")
    db_path = tmp_path / "small.db"
    count = load(csv_path, db_path)
    assert count == 2
    assert total_for(db_path, "food", "2026-11-01", "2026-12-01") == 150.5
    assert total_for(db_path, "transport", "2026-11-01", "2026-12-01") == 0.0   


def test_cli_wrong_command_prints_usage():
    result = subprocess.run([sys.executable, "-m", "src.expense_db", "totla", "x.db", "food", "2026-11-01", "2026-12-01"], capture_output=True, text=True)
    assert result.returncode == 1
    assert "Usage" in result.stdout


def test_cli_load_creates_database(tmp_path):
    db_path = tmp_path / "cli.db"
    result = subprocess.run([sys.executable, "-m", "src.expense_db", "load", "data/messy_sample.csv", str(db_path)], capture_output=True, text=True)
    assert result.returncode == 0
    assert "69 rows saved" in result.stdout
    assert db_path.exists()


def test_cli_total_prints_total(tmp_path):
    db_path = tmp_path / "cli.db"
    make_db(db_path)
    result = subprocess.run([sys.executable, "-m", "src.expense_db", "total", str(db_path), "food", "2026-11-15", "2026-12-01"], capture_output=True, text=True)
    assert result.returncode == 0
    assert "Total for food: 50.0" in result.stdout     