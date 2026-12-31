# For Loops: Medium Exercise 04 (14 of 35): Interval Workout

## Objective

Practice using **nested loops** (one `for` loop inside another).

## Problem

An interval workout has several **sets**, and each set has the same number of **reps** (short runs). The runner rests between sets. Write a **complete program** that prints the whole workout and the total distance.

## A Tool You Will Need: Nested Loops

A loop can sit inside another loop. For **each single pass** of the outer loop, the inner loop runs **from start to finish**. Indentation shows which loop a line belongs to.

## Requirements

1. Ask for these three values, in this order, and convert each to a whole number:
   - `Enter number of sets: `
   - `Enter reps per set: `
   - `Enter distance per rep in meters: `
2. Use an outer `for` loop for the sets and an inner `for` loop for the reps.
3. For each rep, print `Set S, Rep R: D m`. Sets start at 1, and reps start again at 1 in every set.
4. Print `Rest` **between** sets: after each set except the last one.
5. Keep a running total of the distance by adding to it once per rep.
6. After both loops, print `Total distance: T m` exactly once.

## Input and Output

**Input:** Three whole numbers, each 1 or greater. You may assume they are valid.

**Output:** One line per rep, the rest lines, then the total.

## Examples

Example 1:

```text
Enter number of sets: 2
Enter reps per set: 3
Enter distance per rep in meters: 200
Set 1, Rep 1: 200 m
Set 1, Rep 2: 200 m
Set 1, Rep 3: 200 m
Rest
Set 2, Rep 1: 200 m
Set 2, Rep 2: 200 m
Set 2, Rep 3: 200 m
Total distance: 1200 m
```

Example 2:

```text
Enter number of sets: 1
Enter reps per set: 1
Enter distance per rep in meters: 400
Set 1, Rep 1: 400 m
Total distance: 400 m
```

## Constraints

- Do not calculate the total with a multiplication formula.
- Do not use `sum()`, a `while` loop, lists, or functions of your own.

## Optional Hint

Ask two questions about the `Rest` line: which loop should it belong to, and on which pass should it be skipped?

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_04.py`, with the output for both examples.
