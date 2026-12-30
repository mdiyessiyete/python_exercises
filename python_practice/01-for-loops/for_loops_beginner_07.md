# For Loops: Beginner Exercise 07 of 35: Lap Time Logger

## Objective

Practice reading a new input on each pass of a `for` loop and adding the values to a running total.

## Problem

A coach records a runner's time for each lap. Write a **complete program** that asks how many laps were run, asks for the time of each lap, and then prints the total time.

## Requirements

1. Ask for the number of laps using the prompt `Enter number of laps: `.
2. Use a `for` loop with `range()` that repeats once per lap.
3. Inside the loop, ask for that lap's time using the prompt `Time for lap N in seconds: `, where `N` is the lap number, starting at 1.
4. Convert all inputs to whole numbers.
5. Add each lap time to a total inside the loop.
6. After the loop, print `Total time: T seconds` exactly once, where `T` is the total.

## Input and Output

**Input:** The number of laps, then one time per lap. All are whole numbers, 1 or greater. You may assume they are valid.

**Output:** The prompts, followed by the total time.

## Examples

Example 1:

```text
Enter number of laps: 3
Time for lap 1 in seconds: 95
Time for lap 2 in seconds: 102
Time for lap 3 in seconds: 99
Total time: 296 seconds
```

Example 2:

```text
Enter number of laps: 1
Time for lap 1 in seconds: 120
Total time: 120 seconds
```

## Constraints

- Do not use `sum()`, a `while` loop, lists, or functions of your own.
- Do not create a separate variable for each lap time, such as `lap1` or `lap2`.

## Optional Hint

One variable can hold a different lap time on each pass, as long as you use its value before the next pass replaces it.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_beginner_07.py`, with the output for both examples.
