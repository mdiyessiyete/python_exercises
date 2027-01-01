# For Loops: Medium Exercise 09 (19 of 35): Running Streak

## Objective

Practice tracking a value that grows, resets and may need to be remembered, all within one `for` loop.

## Problem

A runner records each day as a single letter: `R` for a run day and `X` for a rest day. For example, `RRXR` means two run days, one rest day, then one run day. Write a **complete program** that summarizes the log and finds the **longest streak**, which is the most run days in a row.

## Requirements

1. Ask for the log using the prompt `Enter training log: `.
2. Use one `for` loop that goes directly over the log.
3. Count the run days and the rest days.
4. Track the current streak of run days. A rest day ends the streak.
5. Track the longest streak seen.
6. After the loop, print these three lines in order:

```text
Run days: A
Rest days: B
Longest streak: C
```

## Input and Output

**Input:** One line with at least one character, containing only uppercase `R` and `X`. No error checking is needed.

**Output:** Three result lines. If there are no run days, the longest streak is 0.

## Examples

Example 1:

```text
Enter training log: RRXRRRX
Run days: 5
Rest days: 2
Longest streak: 3
```

Example 2:

```text
Enter training log: XRRXRRRR
Run days: 6
Rest days: 2
Longest streak: 4
```

Example 3:

```text
Enter training log: XXX
Run days: 0
Rest days: 3
Longest streak: 0
```

## Constraints

- Do not use `max()`, `.count()`, `.split()`, a `while` loop, lists, or functions of your own.

## Optional Hint

Check your program with a log that **ends** in its longest streak, such as Example 2. When should the longest value be updated?

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_09.py`, with the output for all three examples.
