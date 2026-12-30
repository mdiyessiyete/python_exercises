# For Loops: Beginner Exercise 03 of 35: Race Countdown

## Objective

Practice using `range()` with a negative step, so a `for` loop counts downward.

## Problem

A race starter counts down before the start. Write a **complete program** that counts down from 10 to 1, then announces the start.

## Requirements

1. Use a `for` loop with `range()` to produce the countdown.
2. Print the numbers from 10 down to 1, including both 10 and 1. Do not print 0.
3. Each countdown line must be in the format `Starting in N...`, where `N` is the current number.
4. Let `range()` produce the numbers in decreasing order. Do not calculate them by subtracting inside the loop.
5. After the loop, print `Go!` exactly once.

## Input and Output

**Input:** None.

**Output:** Ten countdown lines and one final line.

## Example

Expected output:

```text
Starting in 10...
Starting in 9...
Starting in 8...
Starting in 7...
Starting in 6...
Starting in 5...
Starting in 4...
Starting in 3...
Starting in 2...
Starting in 1...
Go!
```

## Constraints

- Use only two `print()` calls.
- Do not use `reversed()`, a `while` loop, lists, or functions of your own.

## Optional Hint

To count downward, think about which direction the step should move, and where the loop must stop so that 1 is still included.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_beginner_03.py`, together with the output you got.
