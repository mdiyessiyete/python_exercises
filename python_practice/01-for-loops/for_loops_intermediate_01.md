# For Loops: Intermediate Exercise 01 (21 of 35): Top Two Times

## Objective

Practice keeping two related "best so far" values correct in one `for` loop, including ties and missing values.

## Problem

A coach wants a runner's **fastest** and **second fastest** lap times. Write a **complete program** that reads the lap times one at a time and reports both.

## Requirements

1. Ask for the number of laps using the prompt `Enter number of laps: `.
2. Use one `for` loop with `range()` to ask for each time, using the prompt `Time for lap N in seconds: `, with `N` starting at 1.
3. Convert all inputs to whole numbers.
4. The fastest time is the **smallest** time entered.
5. The second fastest is the smallest time that is **different from and larger than** the fastest. A repeated fastest time does not count as second.
6. After the loop, print `Fastest: F seconds`.
7. Then print `Second fastest: S seconds`, or `Second fastest: none` if there is no second time.

## Input and Output

**Input:** The number of laps, then one time per lap. All are whole numbers, 1 or greater. There is no maximum time. You may assume the input is valid.

**Output:** The prompts and the two result lines.

## Examples

Example 1:

```text
Enter number of laps: 4
Time for lap 1 in seconds: 101
Time for lap 2 in seconds: 96
Time for lap 3 in seconds: 99
Time for lap 4 in seconds: 96
Fastest: 96 seconds
Second fastest: 99 seconds
```

Example 2:

```text
Enter number of laps: 3
Time for lap 1 in seconds: 99
Time for lap 2 in seconds: 95
Time for lap 3 in seconds: 90
Fastest: 90 seconds
Second fastest: 95 seconds
```

Example 3:

```text
Enter number of laps: 3
Time for lap 1 in seconds: 90
Time for lap 2 in seconds: 90
Time for lap 3 in seconds: 90
Fastest: 90 seconds
Second fastest: none
```

## Constraints

- Use only one loop.
- Do not use `min()`, `sorted()`, a `while` loop, lists, or functions of your own.

## Optional Hint

A new time can be one of several things compared with your two saved values. Write those cases down before coding. In particular, what should happen to the old fastest time when a faster one arrives?

## What to Submit

Send your code, either pasted in the chat or as `for_loops_intermediate_01.py`, with the output for all three examples.
