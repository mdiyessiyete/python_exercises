# For Loops: Medium Exercise 02 (12 of 35): Bib Code Analyzer

## Objective

Practice using one `for` loop over a string to sort characters into categories and to keep several totals at once.

## Problem

Race bibs carry codes made of letters, digits and symbols. Write a **complete program** that asks for a code and reports what it is made of.

## Tools You Will Need

These string methods answer `True` or `False` about a character `ch`:

| Method | True when `ch` is |
|---|---|
| `ch.isupper()` | an uppercase letter |
| `ch.islower()` | a lowercase letter |
| `ch.isdigit()` | a digit |

A digit taken from a string is still text. `"2"` is not the number `2` until you convert it.

## Requirements

1. Ask for the code using the prompt `Enter bib code: `.
2. Use a `for` loop that goes directly over the code, without `range()` or index numbers.
3. Count the uppercase letters, lowercase letters, digits and other characters. Each character belongs to exactly one of these four groups. Spaces and symbols are "other".
4. Also add up the **values** of the digits.
5. After the loop, print these five lines in this order:

```text
Uppercase: A
Lowercase: B
Digits: C
Other: D
Digit sum: E
```

## Input and Output

**Input:** One code with at least one character, using ordinary keyboard letters, digits, spaces and symbols. No error checking is needed.

**Output:** The five summary lines. A group with nothing in it shows 0.

## Examples

Example 1:

```text
Enter bib code: RUN-21k!
Uppercase: 3
Lowercase: 1
Digits: 2
Other: 2
Digit sum: 3
```

Example 2:

```text
Enter bib code: abc
Uppercase: 0
Lowercase: 3
Digits: 0
Other: 0
Digit sum: 0
```

## Constraints

- Use a single `for` loop.
- Do not use `sum()`, `len()`, `.count()`, a `while` loop, lists, or functions of your own.

## Optional Hint

One branch of your decision needs to do two things. To check your counts, the first four numbers should add up to the number of characters you typed.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_02.py`, with the output for both examples.
