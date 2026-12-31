# For Loops: Medium Exercise 05 (15 of 35): Number Staircase

## Objective

Practice using an inner loop whose number of repetitions depends on the outer loop.

## Problem

Write a **complete program** that prints a staircase of digits. Each step is one digit longer than the step above it, and each line ends with the sum of its digits.

## A Tool You Will Need: Building a Line Piece by Piece

Use either of these:

- **Join strings:** start with `line = ""`, then add text with `line += str(number)`. `str()` turns a number into text.
- **Stay on the same line:** `print(number, end="")` prints without moving to a new line.

## Requirements

1. Ask for the height using the prompt `Enter height: `, and convert it to a whole number.
2. Use an outer `for` loop for the rows and an inner `for` loop for the digits in each row.
3. Row `R` contains the digits from 1 to `R`, with no spaces between them.
4. After the digits, each line shows ` = S`, where `S` is the sum of the digits in **that row only**.
5. Calculate `S` by adding inside the inner loop.

## Input and Output

**Input:** One whole number from 1 to 9. You may assume it is valid.

**Output:** One line per row.

## Examples

Example 1:

```text
Enter height: 4
1 = 1
12 = 3
123 = 6
1234 = 10
```

Example 2:

```text
Enter height: 1
1 = 1
```

## Constraints

- Do not use `sum()`, a math formula for the total, or string repetition such as `"1" * 3`.
- Do not use a `while` loop, lists, or functions of your own.

## Optional Hint

Some values should start fresh for every row. Think about where in your code that happens.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_05.py`, with the full output for heights `4` and `1`.
