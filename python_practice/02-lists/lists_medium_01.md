# Python Lists: Medium Exercise 01 (11 of 35)

## Objective

Practice going through a list with a loop and **building new lists** from it based on a condition.

## Problem

Write a **complete program** that separates quiz scores into passing and failing groups, then reports on them. A score of **75 or higher** is passing.

## Requirements

1. Create a list variable named `scores` containing `88`, `62`, `75`, `91`, `70`, `84`, in this order.
2. Build two new lists, `passed` and `failed`, from `scores`. Keep the original order within each group.
3. Do not change `scores`.
4. Print `passed`, then `failed`.
5. Print how many students passed, out of the total number of scores.
6. Print the average of the **passing** scores with two decimal places.
7. If nobody passed, print `Passing average: N/A` instead. The program must not crash.
8. Your program must still work, without changing any line other than the one that creates `scores`, for a different list. Assume it has **at least 1 integer**.

## Input and output

- **Input:** none. Do not use `input()`.
- **Output:** four lines, in the format below.

## Examples

**Example 1** (the list you must submit)

```text
Passed: [88, 75, 91, 84]
Failed: [62, 70]
Pass count: 4 of 6
Passing average: 84.50
```

**Example 2** (for testing only: `scores = [50, 74]`)

```text
Passed: []
Failed: [50, 74]
Pass count: 0 of 2
Passing average: N/A
```

## Constraints

- You may use a `for` loop, `if` / `else`, `print()`, `len()`, `sum()` and list methods.
- Do not use list comprehensions, your own functions, or imports.

## Optional hint

Start with two empty lists. Then decide, one score at a time, which list it belongs in.

## What to submit

Send your code and the output from two runs: one with the list in requirement 1 and one with the list in Example 2.
