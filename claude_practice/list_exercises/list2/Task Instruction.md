# Lists 2: Canteen Sales Tracker

**Difficulty:** Level 2 (Application)

**Topics Covered:** Lists, positions (indexes), loops, running totals, comparisons, returning several values

## Problem Description

The canteen records its total sales at the end of each day. The owner wants to know the overall total, which day sold the most, and which days were slower than average.

## Requirements

Write a function `analyze_sales(sales)` that returns **three values**:

1. `total`: the sum of all sales.
2. `best_day`: the day number with the highest sales. If there's a tie, use the earliest day.
3. `slow_days`: a list of day numbers whose sales are **below** the average.

Day numbers start at **1**, not 0.

## Input

A list of whole numbers, one for each day, in order.

## Output

The three values, in this order: `total, best_day, slow_days`.

## Constraints

- Don't use `sum()`, `max()`, `min()`, `sorted()`, `.sort()` or `.index()`. Build that logic with loops.
- `len()`, `range()` and `enumerate()` are allowed.
- Sales are zero or positive.
- For an empty list, return `0, None, []`.
- Don't change the original list.

## Sample Execution

```python
print(analyze_sales([450, 300, 720, 500, 720, 210]))
# (2900, 3, [1, 2, 6])

print(analyze_sales([100, 100, 100]))
# (300, 1, [])

print(analyze_sales([]))
# (0, None, [])
```

## Expected Skills

Working with values and their positions, keeping track of the "best so far", and handling ties and empty input.

## Before You Code

In your own words, answer these:

1. What do you need to remember while looking for the best day?
Duplicate values for the highest sales
2. Can you find the slow days in the same loop as the total? Why or why not? No, because we only have the total value once the first loop completes the run

## Test Cases of Your Own

Add two that you think could break your code.

1.
2.
