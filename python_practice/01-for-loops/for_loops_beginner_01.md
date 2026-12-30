# For Loops: Beginner Exercise 01 of 35: Lap Counter

## Objective

Practice using a `for` loop with `range()` to repeat an action, and using the loop variable inside your output.

## Problem

A runner is doing 5 laps around a track. Write a **complete program** that prints one line for each lap, in order, followed by a final message after all the laps are done.

## Requirements

1. Use a `for` loop with `range()` to produce the lap lines.
2. Print the laps in order, from lap 1 to lap 5. There is no lap 0.
3. Each lap line must be in the format `Lap N completed`, where `N` is the lap number.
4. After the loop ends, print `Workout finished!` exactly once.

## Input and Output

**Input:** None. The program does not ask the user for anything.

**Output:** Six lines: five lap lines and one final message.

## Example

Expected output:

```text
Lap 1 completed
Lap 2 completed
Lap 3 completed
Lap 4 completed
Lap 5 completed
Workout finished!
```

Capitalization, spacing and punctuation should match exactly.

## Constraints

- Do not write a separate `print()` for each lap. Your program should have only **two** `print()` calls: one for the lap lines and one for the final message.
- Do not use a `while` loop.
- Do not use lists or functions of your own. They are not needed here.

## Optional Hint

Check which number `range()` starts at by default, and whether it includes the stop value. Indentation decides which lines repeat.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_beginner_01.py`. Include the output you got when you ran it.
