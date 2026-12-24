# SQL queries

This folder contains the SQL queries for the expenses database, saved in `queries.sql`.

## Build the database

The database is generated from the cleaned expense data. Run the following commands in order: 

```
python -m src.load_db
python -m src.add_categories
```

`load_db` creates the `expenses` table (69 valid rows), while `add_categories` adds the `categories` table to the same database file. Both tables are required to run the `JOIN` query.

The database file `data/expenses.db` is not included in the repository because `.gitignore` excludes `*.db` files. After cloning the project, run the two commands above to generate it locally.

## Run the queries

```
python -m src.run_queries
```

This command executes every query in `sql/queries.sql` and prints one result line per query.

## What the queries show

- Total spending per category.
- Count the number of expenses per category.
- Sums food expenses occurring on or after November 15 (9402.0).
- Retrieve all expenses recorded on November 28.
- Total spending per kind, essential or lifestyle, using a JOIN with `categories` (essential 47308.0, lifestyle 14944.0).

## Limitation

Because dates are stored as timestamp strings `like 2026-11-28 00:00:00`, `date <= '2026-11-28'` excludes one row (68 instead of 69). Filter using `date >= start AND date < day_after_end` instead.