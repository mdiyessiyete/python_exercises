# Python Lists: Beginner Exercise 08 of 35

## Objective

Practice sorting a list, and notice the difference between **making a sorted copy** and **sorting the original list**.

## Problem

Write a **complete program** that shows a list of race times in different orders.

## Requirements

1. Create a list variable named `times` containing these integers, in this order: `42`, `37`, `51`, `33`, `46`.
2. Create a second list named `ranked` with the same times in order from smallest to largest, **without changing** `times`.
3. Print `times`, then print `ranked`.
4. Print the two smallest times, taken from `ranked`.
5. After that, sort `times` **itself** from largest to smallest.
6. Print `times` again.
7. Your program must still work, without changing any line other than the one that creates `times`, for a different list. Assume it has **at least 2 numbers**.

## Input and output

- **Input:** none. Do not use `input()`.
- **Output:** four lines, in the format below.

## Examples

**Example 1** (the list you must submit)

```text
Original: [42, 37, 51, 33, 46]
Ranked: [33, 37, 42, 46, 51]
Two fastest: [33, 37]
Slowest first: [51, 46, 42, 37, 33]
```

**Example 2** (for testing only: `times = [60, 45, 60]`)

```text
Original: [60, 45, 60]
Ranked: [45, 60, 60]
Two fastest: [45, 60]
Slowest first: [60, 60, 45]
```

## Constraints

- You may use `print()`, slicing, list methods, and built-in functions that work on a whole list.
- Do not use loops, your own functions, or imports.

## Optional hints

- Python has both a sorting **function** and a sorting **list method**. Find out which one gives back a new list and which one changes the list you already have.
- Both accept a setting that reverses the order.

## What to submit

Send your code and the output you got when you ran it.
