This project helps businesses clean their data and analyse it.
It can help schools and small businesses gain insight into their work.

## How to run

To clean the sample file, give the input file, then the report file name, then the bad rows file name:

```
python -m src.cleaning data/messy_sample.csv data/report.csv data/bad_rows.csv
```

![Output of the cleaning pipeline](docs/run_output.png)

To run the original expense parser:

```
python src\expenses.py
```

## What it produces

This toolkit reads a CSV file of expenses and cleans it: it fixes dates, removes
commas from amounts, makes categories lowercase and removes duplicate rows.

It writes two files:

- The report file (the second name you type): the total amount for each category.
- The bad rows file (the third name you type): the rows that had no valid amount, with the original text kept in the original_amount column, so you can check and fix them.

Rows with a bad amount are never counted in the totals, and they are never hidden.

## SQL queries

You can import the cleaned rows into a SQLite database and analyze them using saved SQL scripts. See `sql/README.md` for details on the setup commands and the queries themselves.

## Limitations

- The parser exclusively supports CSV inputs containing four required fields: date, merchant, amount, and category.
- You must type all three file names every time; there are no default names.
