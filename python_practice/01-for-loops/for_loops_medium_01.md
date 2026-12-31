# For Loops: Medium Exercise 01 (11 of 35): Training Calendar

## Objective

Practice combining a `for` loop, several conditions, a running total and a counter in one program.

## Problem

A runner's training plan depends on the day number. Write a **complete program** that asks how many days to plan, prints the activity for each day, and then summarizes the plan.

## A Tool You Will Need: `%`

The remainder operator `%` gives what is left over after division. `10 % 3` is `1`, and `9 % 3` is `0`. A remainder of `0` means the first number divides evenly by the second.

## Requirements

1. Ask for the number of days using the prompt `Enter number of days: `, and convert it to a whole number.
2. Use a `for` loop with `range()` to go from day 1 up to and including that number.
3. Choose each day's activity with these rules:

| Day number | Line to print | Distance |
|---|---|---|
| Divides evenly by 7 | `Day N: Rest` | 0 km |
| Otherwise, divides evenly by 3 | `Day N: Speed 5 km` | 5 km |
| All other days | `Day N: Easy 3 km` | 3 km |

4. A day that divides by both 3 and 7 (such as day 21) is a **rest** day.
5. Keep a running total of the distance and a count of the rest days.
6. After the loop, print `Total distance: T km`, then `Rest days: R`, each exactly once.

## Input and Output

**Input:** One whole number, 1 or greater. You may assume it is valid.

**Output:** One line per day, followed by the two summary lines.

## Examples

Example 1:

```text
Enter number of days: 7
Day 1: Easy 3 km
Day 2: Easy 3 km
Day 3: Speed 5 km
Day 4: Easy 3 km
Day 5: Easy 3 km
Day 6: Speed 5 km
Day 7: Rest
Total distance: 22 km
Rest days: 1
```

Example 2:

```text
Enter number of days: 2
Day 1: Easy 3 km
Day 2: Easy 3 km
Total distance: 6 km
Rest days: 0
```

## Constraints

- Do not use `sum()`, a `while` loop, lists, or functions of your own.

## Optional Hint

When more than one condition could be true, the order in which you check them matters.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_01.py`, with the output for `7` and `2`. Also run it with `21` and check day 21.
