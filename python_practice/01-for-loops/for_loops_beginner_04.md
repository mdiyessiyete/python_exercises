# For Loops: Beginner Exercise 04 of 35: Training Plan Total

## Objective

Practice using a `for` loop to keep a running total, with a number of repetitions chosen by the user.

## Problem

A beginner runner follows a simple plan: 1 km on day 1, 2 km on day 2, 3 km on day 3, and so on. Write a **complete program** that asks for the number of days, prints the distance for each day, and then prints the total distance.

## Requirements

1. Ask the user for the number of days using the prompt `Enter number of days: `.
2. Convert the input to a whole number.
3. Use a `for` loop with `range()` to go from day 1 up to and **including** the number entered.
4. For each day, print a line in the format `Day N: N km`.
5. Calculate the total distance by adding to it inside the loop.
6. After the loop, print `Total distance: T km` exactly once, where `T` is the total.

## Input and Output

**Input:** One whole number, 1 or greater. You may assume the input is valid, so no error checking is needed.

**Output:** One line per day, followed by the total.

## Examples

Example 1:

```text
Enter number of days: 4
Day 1: 1 km
Day 2: 2 km
Day 3: 3 km
Day 4: 4 km
Total distance: 10 km
```

Example 2:

```text
Enter number of days: 1
Day 1: 1 km
Total distance: 1 km
```

## Constraints

- Do not use `sum()`, a math formula for the total, a `while` loop, lists, or functions of your own.

## Optional Hint

Think about what the total should be before any day has been counted, and where that starting line belongs.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_beginner_04.py`, with the output for two tests: `4` and `1`.
