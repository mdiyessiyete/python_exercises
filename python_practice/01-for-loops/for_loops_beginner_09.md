# For Loops: Beginner Exercise 09 of 35: Pace Check

## Objective

Practice using `if` and `else` inside a `for` loop to treat each value in one of two ways.

## Problem

A runner has a target time for each lap. Write a **complete program** that checks every lap against the target and counts how many laps met it.

## Requirements

1. Ask for the target using the prompt `Enter target time in seconds: `.
2. Then ask for the number of laps using the prompt `Enter number of laps: `.
3. Use a `for` loop with `range()` that repeats once per lap.
4. Inside the loop, ask for the lap time using the prompt `Time for lap N in seconds: `, with `N` starting at 1.
5. Convert all inputs to whole numbers.
6. Use `if` and `else`. If the lap time is **less than or equal to** the target, print `On target`. Otherwise, print `Too slow`.
7. Count the laps that were on target.
8. After the loop, print `Laps on target: C of L` exactly once, where `C` is the count and `L` is the number of laps.

## Input and Output

**Input:** The target, the number of laps, then one time per lap. All are whole numbers, 1 or greater. You may assume they are valid.

**Output:** One result after each lap time, then the summary line.

## Examples

Example 1:

```text
Enter target time in seconds: 100
Enter number of laps: 3
Time for lap 1 in seconds: 95
On target
Time for lap 2 in seconds: 102
Too slow
Time for lap 3 in seconds: 100
On target
Laps on target: 2 of 3
```

Example 2:

```text
Enter target time in seconds: 90
Enter number of laps: 1
Time for lap 1 in seconds: 91
Too slow
Laps on target: 0 of 1
```

## Constraints

- Do not use a `while` loop, lists, or functions of your own.

## Optional Hint

Test a lap time that is exactly equal to the target, and check which message you get.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_beginner_09.py`, with the output for both examples.
