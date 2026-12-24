# Case Study: Cleaning Messy Expense Data

## The problem

Business spreadsheets can easily get messy, leading to wrong totals without you knowing why. Some amounts have commas like "2,400", some have words like "abc" instead of numbers, and some cells are left empty. On top of that, rows can be copied twice by mistake, and small capitalisation differences, like counting "Food" and "food" as two separate groups, can ruin your final numbers.

## What the tool does

The tool reads a CSV file of expenses and fixes the mess. It removes commas from amounts, turns dates into real dates, makes categories lowercase and removes repeated rows. Rows with no valid amount are not hidden. They are saved in a separate file, so the owner can check and fix them. The tool then writes a report with one total for each category.

## The result

I tested it on a file with 100 messy rows. The tool removed 2 repeated rows. Of the 98 rows left, 69 were good and 29 had no valid amount. Every row is accounted for: 100 rows in, 2 repeated, 69 good, 29 in the bad-rows file. One extra row stays in the output because its "abc" amount is not the same as its twin's blank amount, so they do not count as identical rows. The report shows 4 clean categories: food, shopping, transport and entertainment.

## What I would improve

At the moment the tool only reads CSV files with four columns, and you must type all three file names every time. A bad amount like "abc" is now kept in an original_amount column of the bad-rows file, so the original value is not lost. The next version could add default file names.

## How to run it

Run `python -m src.cleaning data/messy_sample.csv data/report.csv data/bad_rows.csv` to clean the sample file and write the two report files. The code and tests are on GitHub: github.com/Hashimi321/Business-Data-Toolkit