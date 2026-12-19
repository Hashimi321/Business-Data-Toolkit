-- Total amount per category
SELECT category, SUM(amount) FROM expenses GROUP BY category;

-- Number of expenses per category
SELECT category, COUNT(*) FROM expenses GROUP BY category;

-- Food total from 15 November onwards
SELECT SUM(amount) FROM expenses WHERE category = 'food' AND date >= '2026-11-15';

-- All expenses on 28 November (safe date range)
SELECT * FROM expenses WHERE date >= '2026-11-28' AND date < '2026-11-29';