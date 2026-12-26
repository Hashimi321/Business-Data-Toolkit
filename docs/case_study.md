# Case Study: Cleaning Messy Expense Data

## The problem

Business spreadsheets can easily get messy, leading to wrong totals without you knowing why. Some amounts have commas like "2,400", some have words like "abc" instead of numbers, and some cells are left empty. On top of that, rows can be copied twice by mistake, and small capitalisation differences, like counting "Food" and "food" as two separate groups, can ruin your final numbers.

## What the tool does

The tool reads a CSV file of expenses and fixes the mess. It removes commas from amounts, turns dates into real dates, makes categories lowercase and removes repeated rows. Rows with no valid amount are not hidden. They are saved in a separate file, so the owner can check and fix them. The tool then writes a report with one total for each category.

## The result

I tested it on a file with 100 messy rows. The tool removed 2 repeated rows. Of the 98 rows left, 69 were good and 29 had no valid amount. Every row is accounted for: 100 rows in, 2 repeated, 69 good, 29 in the bad-rows file. One extra row stays in the output because its "abc" amount is not the same as its twin's blank amount, so they do not count as identical rows. The report shows 4 clean categories: food, shopping, transport and entertainment.

## Version 3: asking questions of the data

Cleaned rows are now stored in SQLite and queried with a two-command CLI tool: `load` saves valid CSV records (`69` rows for the sample file), and `total` sums spending for a category between two dates.

For example, querying `food` spending from November 15 to December 1 returns `9402.0`, matching the result of the earlier standalone SQL query. Category totals across SQL also match the pandas report down to the exact decimal.

Testing date filters highlighted an important detail: because dates are stored as text with timestamps attached, `date <= '2026-11-28'` returned only `68` rows and missed one entry from that day. Switching to a half-open range (`date >= start and date < '2026-11-29'`) captures all `69` rows, which is why the tool treats the start date as inclusive and the end date as exclusive.

The project now has `22` tests, with each new test intentionally failing first to verify it catches errors before passing.

## What I would improve

At the moment the tool only reads CSV files with four columns, and you must type all three file names every time. A bad amount like "abc" is now kept in an original_amount column of the bad-rows file, so the original value is not lost. The next version could add default file names.

Running `load` overwrites the entire `expenses` table on each run and discards invalid rows without exporting them elsewhere. Category filtering is case-sensitive against stored lowercase values, so querying `Food` returns `0.0`.

## How to run it

Run `python -m src.cleaning data/messy_sample.csv data/report.csv data/bad_rows.csv` to clean the sample file and write the two report files. The code and tests are on GitHub: github.com/Hashimi321/Business-Data-Toolkit

Run `python -m src.expense_db load data/messy_sample.csv data/expenses.db` to populate the database, then `python -m src.expense_db total data/expenses.db food 2026-11-15 2026-12-01` to query a total.