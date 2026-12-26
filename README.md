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

## Expense database tool (Version 3)

`src/expense_db.py` is a command-line tool with two commands, `load` and `total`. It cleans expense data from a CSV file, saves the valid rows to a SQLite database, and queries spending totals by category and date range.

Load a CSV into a database:

```
python -m src.expense_db load data/messy_sample.csv data/expenses.db
```

This prints `69 rows saved to data/expenses.db`.

Get the total for one category between two dates:

```
python -m src.expense_db total data/expenses.db food 2026-11-15 2026-12-01
```

This prints `Total for food: 9402.0`, including expenses on the start date and excluding those on or after the end date.

![Output of the database tool](docs/version3_output.png)

If you mistype a command or leave out any arguments, the program prints a usage guide and stops right away.

## Limitations

- The parser exclusively supports CSV inputs containing four required fields: date, merchant, amount, and category.
- You must type all three file names every time; there are no default names.
- `load` replaces the existing `expenses` table on each run rather than appending new rows.
- `load` stores only valid rows and drops records with bad amounts without logging them elsewhere.
- Category queries are case-sensitive and must use the normalized lowercase names stored in the database (such as `food`).
