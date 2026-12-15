This project helps businesses clean their data and analyse it.
It can help schools and small businesses gain insight into their work.

## How to run

To clean the sample file and write the two report files:

```
python -m src.cleaning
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

- report.csv: the total amount for each category for your CSV file.
- bad_rows.csv: the rows that had no valid amount, so you can check and fix them.

Rows with a bad amount are never counted in the totals, and they are never hidden.

## Limitations

- The parser exclusively supports CSV inputs containing four required fields: date, merchant, amount, and category.
- Invalid entries in the amount column, such as "abc", are converted to blank fields, resulting in the loss of the original data when exported to bad_rows.csv.
- The script uses static filenames for both reading and writing data; custom file selection is not currently supported.
