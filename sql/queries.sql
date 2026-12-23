-- Total amount per category
SELECT category, SUM(amount) FROM expenses GROUP BY category;

-- Number of expenses per category
SELECT category, COUNT(*) FROM expenses GROUP BY category;

-- Food total from 15 November onwards
SELECT SUM(amount) FROM expenses WHERE category = 'food' AND date >= '2026-11-15';

-- All expenses on 28 November (safe date range)
SELECT * FROM expenses WHERE date >= '2026-11-28' AND date < '2026-11-29';


-- Total spent per kind (essential or lifestyle)
SELECT categories.kind, SUM(expenses.amount)
FROM expenses
JOIN categories ON expenses.category = categories.category
GROUP BY categories.kind;