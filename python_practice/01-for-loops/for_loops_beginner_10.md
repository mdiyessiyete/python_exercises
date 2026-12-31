# For Loops: Beginner Exercise 10 of 35: Fastest Lap

## Objective

Practice keeping track of the "best so far" value while a `for` loop runs.

## Problem

Write a **complete program** that asks for a runner's lap times and reports the fastest lap: its time and its lap number.

## Requirements

1. Ask for the number of laps using the prompt `Enter number of laps: `.
2. Use a `for` loop with `range()` that repeats once per lap.
3. Inside the loop, ask for the lap time using the prompt `Time for lap N in seconds: `, with `N` starting at 1.
4. Convert all inputs to whole numbers.
5. Find the fastest lap, which is the **smallest** time.
6. If two laps tie for fastest, report the **earlier** lap.
7. After the loop, print `Fastest lap: lap N at T seconds` exactly once.

## Input and Output

**Input:** The number of laps, then one time per lap. All are whole numbers, 1 or greater. There is no maximum lap time. You may assume the input is valid.

**Output:** The prompts, followed by the result line.

## Examples

Example 1:

```text
Enter number of laps: 4
Time for lap 1 in seconds: 101
Time for lap 2 in seconds: 96
Time for lap 3 in seconds: 99
Time for lap 4 in seconds: 96
Fastest lap: lap 2 at 96 seconds
```

Example 2:

```text
Enter number of laps: 1
Time for lap 1 in seconds: 5000
Fastest lap: lap 1 at 5000 seconds
```

## Constraints

- Do not use `min()`, `sorted()`, a `while` loop, lists, or functions of your own.

## Optional Hint

You need to remember two things between passes. Think carefully about what they should be when the very first lap arrives, keeping Example 2 in mind.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_beginner_10.py`, with the output for both examples.
