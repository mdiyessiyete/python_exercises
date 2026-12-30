# For Loops: Beginner Exercise 06 of 35: Split Time Table

## Objective

Practice using the loop variable in a calculation, so each pass of a `for` loop produces a different result.

## Problem

A runner keeps a steady pace and wants to know the elapsed time at every kilometer mark. Write a **complete program** that asks for the pace and the race distance, prints the time at each kilometer, and then prints the finish time.

## Requirements

1. Ask for the pace using the prompt `Enter pace in minutes per km: `.
2. Then ask for the distance using the prompt `Enter distance in km: `.
3. Convert both inputs to whole numbers.
4. Use a `for` loop with `range()` to go from kilometer 1 up to and **including** the distance.
5. For each kilometer, print `Km N: T min`, where `T` is the elapsed time at that mark (`N` multiplied by the pace).
6. After the loop, print `Finish time: F min` exactly once, where `F` is the time for the full distance.

## Input and Output

**Input:** Two whole numbers, each 1 or greater. You may assume they are valid, so no error checking is needed.

**Output:** One line per kilometer, followed by the finish time.

## Examples

Example 1:

```text
Enter pace in minutes per km: 7
Enter distance in km: 4
Km 1: 7 min
Km 2: 14 min
Km 3: 21 min
Km 4: 28 min
Finish time: 28 min
```

Example 2:

```text
Enter pace in minutes per km: 6
Enter distance in km: 1
Km 1: 6 min
Finish time: 6 min
```

## Constraints

- Do not use a `while` loop, lists, or functions of your own.

## Optional Hint

You already have everything needed to work out the finish time without depending on anything the loop leaves behind.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_beginner_06.py`, with the output for both examples.
