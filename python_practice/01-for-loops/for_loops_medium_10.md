# For Loops: Medium Exercise 10 (20 of 35): Relay Team Winner

## Objective

Combine nested loops, a total for each group, and tracking the best result.

## Problem

In a relay race, a team's time is the sum of its runners' times. Write a **complete program** that reads every runner's time, reports each team's total, and announces the winning team.

## Requirements

1. Ask for `Enter number of teams: ` and then `Enter runners per team: `. Convert both to whole numbers.
2. Use an outer `for` loop for the teams and an inner `for` loop for the runners.
3. For each runner, ask for the time using the prompt `Team T, runner R time in seconds: `. Teams start at 1, and runners start again at 1 in each team. Convert to a whole number.
4. Add up each team's total **inside the inner loop**.
5. After each team's runners, print `Team T total: X seconds`.
6. The winner is the team with the **smallest** total. If teams tie, the **earlier** team wins.
7. After all the teams, print `Winner: Team T with X seconds` exactly once.

## Input and Output

**Input:** All whole numbers, 1 or greater. There is no maximum time. You may assume the input is valid.

**Output:** The prompts, one total line per team, and the winner.

## Examples

Example 1:

```text
Enter number of teams: 3
Enter runners per team: 2
Team 1, runner 1 time in seconds: 300
Team 1, runner 2 time in seconds: 310
Team 1 total: 610 seconds
Team 2, runner 1 time in seconds: 295
Team 2, runner 2 time in seconds: 290
Team 2 total: 585 seconds
Team 3, runner 1 time in seconds: 305
Team 3, runner 2 time in seconds: 280
Team 3 total: 585 seconds
Winner: Team 2 with 585 seconds
```

Example 2:

```text
Enter number of teams: 1
Enter runners per team: 1
Team 1, runner 1 time in seconds: 5000
Team 1 total: 5000 seconds
Winner: Team 1 with 5000 seconds
```

## Constraints

- Do not use `min()`, `sum()`, `sorted()`, a `while` loop, lists, or functions of your own.

## Optional Hint

You solved two parts of this already, in Exercises 10 and 16. Decide which lines belong to the inner loop, which to the outer loop, and which come after both.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_10.py`, with the full output for both examples.
