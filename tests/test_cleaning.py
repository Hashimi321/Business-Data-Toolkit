from src.cleaning import load_expenses, split_bad_amounts, totals_by_category, save_report, save_bad_rows, run_pipeline
import subprocess
import sys

def test_load_expenses_date_type():
    df = load_expenses("data/sample_expenses.csv")
    assert str(df["date"].dtype) == "datetime64[us]"


def test_load_expenses_amount_numeric():
    df = load_expenses("data/sample_expenses.csv")
    assert str(df["amount"].dtype) == "float64"
    assert df["amount"].isna().sum() == 2


def test_load_expenses_category_lowercase():
    df = load_expenses("data/sample_expenses.csv")
    assert list(df["category"].unique()) == ["shopping", "food", "transport"]    


def test_load_expenses_no_duplicates():
    df = load_expenses("data/sample_expenses.csv")
    assert df.duplicated().sum() == 0
    assert len(df) == 7    


def test_split_bad_amounts():
    df = load_expenses("data/sample_expenses.csv")
    good, bad = split_bad_amounts(df)
    assert len(good) == 5
    assert len(bad) == 2
    assert len(good) + len(bad) == len(df)    


def test_totals_by_category():
    df = load_expenses("data/sample_expenses.csv")
    totals = totals_by_category(df)
    assert totals["food"] == 1750.5
    assert totals["shopping"] == 5500.0
    assert totals["transport"] == 800.0    


def test_save_report(tmp_path):
    df = load_expenses("data/sample_expenses.csv")
    path = tmp_path / "report.csv"
    save_report(totals_by_category(df), path)
    lines = path.read_text().splitlines()
    assert lines[0] == "category,total"
    assert len(lines) == 4    


def test_save_bad_rows(tmp_path):
    df = load_expenses("data/sample_expenses.csv")
    good, bad = split_bad_amounts(df)
    path = tmp_path / "bad_rows.csv"
    save_bad_rows(bad, path)
    lines = path.read_text().splitlines()
    assert lines[0] == "date,merchant,amount,category,original_amount"
    assert len(lines) == 3  


def test_run_pipeline(tmp_path):
    report = tmp_path / "report.csv"
    bad = tmp_path / "bad_rows.csv"
    result = run_pipeline("data/sample_expenses.csv", report, bad)
    assert result == (5, 2)
    assert report.exists()
    assert bad.exists()     


def test_run_pipeline_messy_sample(tmp_path):
    report = tmp_path / "report.csv"
    bad = tmp_path / "bad_rows.csv"
    good_count, bad_count = run_pipeline("data/messy_sample.csv", report, bad)
    assert good_count + bad_count == 98
    assert bad_count == 29    


def test_bad_rows_keep_original_amount(tmp_path):
    csv_path = tmp_path / "small.csv"
    csv_path.write_text("date,merchant,amount,category\n2026-11-01,Daraz,abc,food\n2026-11-02,Careem,500,transport\n")
    df = load_expenses(csv_path)
    good, bad = split_bad_amounts(df)
    path = tmp_path / "bad_rows.csv"
    save_bad_rows(bad, path)
    lines = path.read_text().splitlines()
    assert len(lines) == 2
    assert lines[1] == "2026-11-01,Daraz,,food,abc"


def test_cli_usage_message_when_no_names():
    result = subprocess.run([sys.executable, "-m", "src.cleaning"], capture_output=True, text=True)
    assert result.returncode == 1
    assert "Usage" in result.stdout

def test_cli_creates_output_files(tmp_path):
    report = tmp_path / "my_report.csv"
    bad = tmp_path / "my_bad.csv"
    result = subprocess.run([sys.executable, "-m", "src.cleaning", "data/messy_sample.csv", str(report), str(bad)], capture_output=True, text=True)
    assert result.returncode == 0
    assert "69 good rows, 29 bad rows" in result.stdout
    assert report.exists()
    assert bad.exists()    

