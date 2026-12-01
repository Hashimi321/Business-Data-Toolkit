
import pytest

from src.expenses import parse_line

def test_parse_line_valid():
    result = parse_line("2026-11-01 | Daraz | 4,500.00 | shopping")
    assert result["amount"] == 4500.0


def test_parse_line_bad_amount():
    with pytest.raises(ValueError):
        parse_line("2026-11-02 | Netflix | abc | entertainment")


def test_parse_line_bad_date():
    with pytest.raises(ValueError):
        parse_line("2026-13-05 | Daraz | 1,000 | shopping")        
