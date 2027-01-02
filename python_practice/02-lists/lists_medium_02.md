# Python Lists: Medium Exercise 02 (12 of 35)

## Objective

Practice building lists **without repeated values**, and using membership checks and counting together.

## Problem

Some people signed an attendance sheet more than once. Write a **complete program** that cleans up the sheet and reports the repeats.

## Requirements

1. Create a list variable named `sign_ins` containing `"Ana"`, `"Ben"`, `"Ana"`, `"Carlo"`, `"Ben"`, `"Ana"`, in this order.
2. Build a list named `attendees` with each name **once**, in the order the names **first appear** in `sign_ins`.
3. Build a list named `repeaters` with each name that appears **more than once** in `sign_ins`, listed once, also in **first-appearance** order.
4. Print `attendees`, then `repeaters`.
5. Print the number of extra sign-ins: the total number of sign-ins minus the number of different people.
6. Do not change `sign_ins`.
7. Your program must still work, without changing any line other than the one that creates `sign_ins`, for a different list. The list may be **empty**.

Names are case-sensitive.

## Input and output

- **Input:** none. Do not use `input()`.
- **Output:** three lines, in the format below.

## Examples

**Example 1** (the list you must submit)

```text
Attendees: ['Ana', 'Ben', 'Carlo']
Signed more than once: ['Ana', 'Ben']
Extra sign-ins: 3
```

**Example 2** (for testing only: `sign_ins = ["Ben", "Ana", "Ana", "Ben"]`)

```text
Attendees: ['Ben', 'Ana']
Signed more than once: ['Ben', 'Ana']
Extra sign-ins: 2
```

**Example 3** (for testing only: `sign_ins = []`)

```text
Attendees: []
Signed more than once: []
Extra sign-ins: 0
```

## Constraints

- You may use `for` loops, `if` statements, `print()`, `len()` and list methods.
- Do not use `set()`, dictionaries, list comprehensions, your own functions, or imports.

## Optional hint

Solve requirement 2 first and check its output. Then think about which of your two lists would be the easiest one to go through for requirement 3.

## What to submit

Send your code and the output from runs with at least two of the example lists.
