# For Loops: Medium Exercise 06 (16 of 35): Weekly Mileage

## Objective

Practice keeping a total for each group and a total for everything, using nested loops.

## Problem

A runner logs distances for several weeks. Write a **complete program** that reads the distances, reports each week's total, and then reports the overall total.

## Requirements

1. Ask for `Enter number of weeks: ` and then `Enter runs per week: `. Convert both to whole numbers.
2. Use an outer `for` loop for the weeks and an inner `for` loop for the runs.
3. For each run, ask for the distance using the prompt `Week W, run R distance in km: `. Weeks start at 1, and runs start again at 1 each week. Convert to a whole number.
4. Keep a **weekly total** and a **grand total**. Add each distance to **both** inside the inner loop.
5. After each week's runs, print `Week W total: X km`, counting that week's runs only.
6. After all the weeks, print `Grand total: G km` exactly once.

## Input and Output

**Input:** All whole numbers. Weeks and runs per week are 1 or greater. A distance is 0 or greater. You may assume the input is valid.

**Output:** The prompts, one total line per week, and the grand total.

## Examples

Example 1:

```text
Enter number of weeks: 2
Enter runs per week: 3
Week 1, run 1 distance in km: 3
Week 1, run 2 distance in km: 5
Week 1, run 3 distance in km: 4
Week 1 total: 12 km
Week 2, run 1 distance in km: 6
Week 2, run 2 distance in km: 0
Week 2, run 3 distance in km: 7
Week 2 total: 13 km
Grand total: 25 km
```

Example 2:

```text
Enter number of weeks: 1
Enter runs per week: 1
Week 1, run 1 distance in km: 10
Week 1 total: 10 km
Grand total: 10 km
```

## Constraints

- Do not use `sum()`, a `while` loop, lists, or functions of your own.

## Optional Hint

You have two totals with different lifetimes. For each one, ask: when should it go back to zero?

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_06.py`, with the full output for both examples.
