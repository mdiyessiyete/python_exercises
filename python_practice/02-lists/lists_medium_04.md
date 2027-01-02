# Python Lists: Medium Exercise 04 (14 of 35)

## Objective

Practice combining **slices** to rearrange a list, and handling input that goes past the end of the list.

## Problem

Four people take turns on cleaning duty. Each day, the person at the front moves to the back. Write a **complete program** that shows the duty order after a given number of days.

## A short introduction

- Two lists can be joined with `+`. For example, `[1, 2] + [3]` gives `[1, 2, 3]`.
- The `%` operator gives the **remainder** of a division. For example, `7 % 3` is `1`.

## Requirements

1. Create a list variable named `people` containing `"Ana"`, `"Ben"`, `"Carlo"`, `"Dina"`, in this order.
2. Ask for the number of days using exactly this prompt: `Days passed: ` (with a space after the colon).
3. Build a new list named `rotated` showing the order after that many days.
4. Do not change `people`.
5. Print `people`, then `rotated`.
6. Print who is on duty today (the front of `rotated`) and who was on duty the day before (the back of `rotated`).
7. The program must work for any number of days from `0` upward, including numbers **larger than the list**.
8. Your program must still work, without changing any line other than the one that creates `people`, for a different list. Assume it has **at least 1 name**.

## Input and output

- **Input:** one whole number, `0` or greater. You may assume it is valid.
- **Output:** four lines after the prompt.

## Examples

**Example 1**

```text
Days passed: 1
Original: ['Ana', 'Ben', 'Carlo', 'Dina']
Rotated: ['Ben', 'Carlo', 'Dina', 'Ana']
Today: Ben
Day before: Ana
```

**Example 2**

```text
Days passed: 6
Original: ['Ana', 'Ben', 'Carlo', 'Dina']
Rotated: ['Carlo', 'Dina', 'Ana', 'Ben']
Today: Carlo
Day before: Ben
```

**Example 3**

```text
Days passed: 0
Original: ['Ana', 'Ben', 'Carlo', 'Dina']
Rotated: ['Ana', 'Ben', 'Carlo', 'Dina']
Today: Ana
Day before: Dina
```

For `0` days, simply treat the person at the back as the "day before".

## Constraints

- You may use `input()`, `int()`, `print()`, `len()`, slicing, `+` and `%`.
- Do not use loops, your own functions, or imports.

## Optional hint

Write the list on paper and rotate it by 1, then by 2. Notice that each result is made of two pieces of the original. Then ask what happens after exactly 4 days.

## What to submit

Send your code and the output from runs with `1`, `6` and `0`.
