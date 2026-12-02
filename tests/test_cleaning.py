from src.cleaning import load_expenses

def test_load_expenses_date_type():
    df = load_expenses("data/sample_expenses.csv")
    assert str(df["date"].dtype) == "datetime64[us]"