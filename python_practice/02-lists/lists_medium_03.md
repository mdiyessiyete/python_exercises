# Python Lists: Medium Exercise 03 (13 of 35)

## Objective

Practice working with **parallel lists**: separate lists where the same index refers to the same item.

## Problem

You are totalling a school supplies receipt. Write a **complete program** that calculates the cost of each line and finds the biggest one.

## Requirements

1. Create these three lists:
   - `items`: `"notebook"`, `"pen"`, `"eraser"`
   - `prices`: `45`, `12`, `8`
   - `quantities`: `2`, `5`, `1`
2. Build a list named `line_totals`, where each entry is the price times the quantity for that item.
3. For each item, print its name and line total.
4. Print `line_totals`, then the grand total.
5. Print the name and line total of the **biggest** line. If two or more are tied, report the one that comes **first**.
6. Your program must still work, without changing any lines other than those that create the three lists, for different data. Assume the three lists have the **same length**, at least **1** item, and only non-negative integers for prices and quantities.

## Input and output

- **Input:** none. Do not use `input()`.
- **Output:** one line per item, followed by three summary lines.

## Examples

**Example 1** (the data you must submit)

```text
notebook: 90
pen: 60
eraser: 8
Line totals: [90, 60, 8]
Grand total: 158
Biggest expense: notebook (90)
```

**Example 2** (for testing only: `items = ["bag", "ruler"]`, `prices = [300, 25]`, `quantities = [1, 12]`)

```text
bag: 300
ruler: 300
Line totals: [300, 300]
Grand total: 600
Biggest expense: bag (300)
```

## Constraints

- You may use `for` loops, `range()`, `if` statements, `print()`, `len()`, `sum()`, `max()` and list methods.
- Do not use `zip()`, `enumerate()`, list comprehensions, dictionaries, your own functions, or imports.

## Optional hint

One position number can be used to look into all three lists. For requirement 5, you already know a method that tells you *where* a value is.

## What to submit

Send your code and the output from two runs: Example 1 and Example 2.
