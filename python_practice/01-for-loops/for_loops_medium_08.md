# For Loops: Medium Exercise 08 (18 of 35): Factor Finder

## Objective

Practice testing every number in a range, collecting results with a counter and a total, and using them to reach a conclusion after the loop.

## Problem

A **factor** of a number divides it with no remainder. For example, the factors of 6 are 1, 2, 3 and 6. Write a **complete program** that lists the factors of a number and says whether the number is prime.

A **prime** number has exactly two factors: 1 and itself. The number 1 has only one factor, so it is not prime.

## Requirements

1. Ask for the number using the prompt `Enter a number: `, and convert it to a whole number.
2. Use a `for` loop with `range()` to check every whole number from 1 up to and **including** the number.
3. For each factor, print `Factor: F`, in increasing order.
4. Count the factors and add them up inside the loop.
5. After the loop, print `Number of factors: C`, then `Sum of factors: S`.
6. Then print `Prime` or `Not prime`.

## Input and Output

**Input:** One whole number, 1 or greater. You may assume it is valid.

**Output:** One line per factor, followed by the three summary lines.

## Examples

Example 1:

```text
Enter a number: 12
Factor: 1
Factor: 2
Factor: 3
Factor: 4
Factor: 6
Factor: 12
Number of factors: 6
Sum of factors: 28
Not prime
```

Example 2:

```text
Enter a number: 7
Factor: 1
Factor: 7
Number of factors: 2
Sum of factors: 8
Prime
```

Example 3:

```text
Enter a number: 1
Factor: 1
Number of factors: 1
Sum of factors: 1
Not prime
```

## Constraints

- Do not use `sum()`, `len()`, a `while` loop, lists, or functions of your own.
- Use one `for` loop.

## Optional Hint

You do not need a separate test to decide whether the number is prime. Look at what you have already collected.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_08.py`, with the output for all three examples.
