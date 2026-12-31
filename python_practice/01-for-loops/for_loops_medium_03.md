# For Loops: Medium Exercise 03 (13 of 35): Split Analyzer

## Objective

Practice using the loop variable to decide which running total each value belongs to, then comparing the totals after the loop.

## Problem

Runners compare the first half of a run with the second half. A **negative split** means the second half was faster (less time). A **positive split** means the second half was slower. Write a **complete program** that reads the lap times and reports which kind of split it was.

## A Tool You Will Need: `//`

The floor division operator `//` divides and gives a whole number result. `8 // 2` is `4`, whereas `8 / 2` is `4.0`.

## Requirements

1. Ask for the number of laps using the prompt `Enter number of laps: `.
2. Use **one** `for` loop with `range()` to ask for every lap time, using the prompt `Time for lap N in seconds: `, with `N` starting at 1.
3. Convert all inputs to whole numbers.
4. Add each time to either a first half total or a second half total. With 6 laps, laps 1 to 3 are the first half and laps 4 to 6 are the second half.
5. After the loop, print `First half: A seconds` and then `Second half: B seconds`.
6. Then print exactly one of these lines:
   - `Negative split` if the second half total is less than the first
   - `Positive split` if the second half total is greater than the first
   - `Even split` if the two totals are equal

## Input and Output

**Input:** The number of laps, which is an **even** whole number of 2 or more, then one time per lap (whole numbers, 1 or greater). You may assume the input is valid.

**Output:** The prompts, the two totals and the result.

## Examples

Example 1:

```text
Enter number of laps: 4
Time for lap 1 in seconds: 100
Time for lap 2 in seconds: 102
Time for lap 3 in seconds: 98
Time for lap 4 in seconds: 97
First half: 202 seconds
Second half: 195 seconds
Negative split
```

Example 2:

```text
Enter number of laps: 2
Time for lap 1 in seconds: 90
Time for lap 2 in seconds: 90
First half: 90 seconds
Second half: 90 seconds
Even split
```

## Constraints

- Use only one loop.
- Do not use `sum()`, a `while` loop, lists, or functions of your own.

## Optional Hint

Work out on paper which lap number is the last one in the first half when there are 2, 4 and 6 laps.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_03.py`, with the output for both examples. Also test a positive split of your own.
