This project helps businesses clean their data and analyse it.
It can help schools and small businesses gain insight into their work.

## How to run

To clean the sample file and write the two report files:

```
python -m src.cleaning
```

To run the original expense parser:

```
python src\expenses.py
```

## What it produces

This toolkit reads a CSV file of expenses and cleans it: it fixes dates, removes
commas from amounts, makes categories lowercase and removes duplicate rows.

It writes two files:

- report.csv: the total amount for each category for your CSV file.
- bad_rows.csv: the rows that had no valid amount, so you can check and fix them.

Rows with a bad amount are never counted in the totals, and they are never hidden.