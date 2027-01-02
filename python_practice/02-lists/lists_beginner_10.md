# Python Lists: Beginner Exercise 10 of 35

## Objective

Review the Beginner skills together: adding, removing, sorting, slicing and totalling.

## Problem

In a game, your lowest score is thrown away. Write a **complete program** that adds a new score to your list, removes the lowest one, and reports the results.

## Requirements

1. Create a list variable named `points` containing these integers, in this order: `12`, `7`, `15`.
2. Ask for a new score using exactly this prompt: `New score: ` (with a space after the colon).
3. Add the new score, **as an integer**, to the end of `points`.
4. Print all the scores.
5. Remove **one** copy of the lowest score from `points`.
6. Print the kept scores, in their original order.
7. Print the two highest kept scores, highest first, **without changing the order** of `points`.
8. Print the total of the kept scores.
9. Your program must still work, without changing any line other than the one that creates the list, for a different starting list. Assume it has **at least 2 integers**.

## Input and output

- **Input:** one whole number. You may assume the user types a valid one. `input()` gives you **text**, so you need `int()` to turn it into a number.
- **Output:** four lines after the prompt, in the format below.

## Examples

**Example 1**

```text
New score: 10
All scores: [12, 7, 15, 10]
Kept scores: [12, 15, 10]
Top two: [15, 12]
Total: 37
```

**Example 2** (the new score is the lowest)

```text
New score: 3
All scores: [12, 7, 15, 3]
Kept scores: [12, 7, 15]
Top two: [15, 12]
Total: 34
```

**Example 3** (the lowest score appears twice)

```text
New score: 7
All scores: [12, 7, 15, 7]
Kept scores: [12, 15, 7]
Top two: [15, 12]
Total: 34
```

## Constraints

- You may use `input()`, `int()`, `print()`, slicing, list methods, and built-in functions that work on a whole list.
- Do not use loops, your own functions, or imports.

## What to submit

Send your code and the output from at least two runs, using different new scores.
