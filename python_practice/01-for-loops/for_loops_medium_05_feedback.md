# Exercise Feedback: For Loops Medium 05 (15 of 35), Number Staircase

## 1. Overall Assessment

**Partially correct. Needs revision.** Your output is right, but requirement 5 is not met: the sum is not added inside the inner loop.

## Your Submission

```python
height = int(input("Enter height: "))

total = 0
for row in range(1, height + 1):
    for digit in range(1, row + 1):
        print(f"{digit}", end="")
    total += digit
    print(f" = {total}")
```

## 2. What You Did Correctly

- `range(1, row + 1)` makes the inner loop longer on each row.
- `end=""` keeps the digits on one line with no spaces.
- The `print()` of the total is in the outer loop only, so it ends each row once.

## 3. What Could Be Improved

The change needed is covered in section 4. No other changes are needed.

## 4. Errors and Issues

**The total is added in the outer loop.** `total += digit` is lined up with the inner `for`, so it runs once per row, after the inner loop has finished. At that moment `digit` holds its last value, which equals `row`.

It still prints the right numbers because each row is the row above plus one new digit, and you never reset `total`:

| Row | Added | `total` | Real sum of the row |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 3 | 1 + 2 = 3 |
| 3 | 3 | 6 | 1 + 2 + 3 = 6 |

That is a sharp pattern, but it depends on this particular staircase. If each row started at 2, or showed only odd digits, the totals could be wrong.

To fix it, start the total fresh for each row and add every digit as it is printed.

**Find:**

```python
total = 0
for row in range(1, height + 1):
    for digit in range(1, row + 1):
        print(f"{digit}", end="")
    total += digit
    print(f" = {total}")
```

**Replace** with:

```python
for row in range(1, height + 1):
    total = 0
    for digit in range(1, row + 1):
        print(f"{digit}", end="")
        total += digit
    print(f" = {total}")
```

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Prompt and whole number conversion | Pass | Matches exactly |
| Outer loop for rows, inner loop for digits | Pass | Correctly nested |
| Row `R` shows 1 to `R` without spaces | Pass | Uses `end=""` |
| ` = S` with the sum of that row | Pass | The values are correct |
| Add inside the inner loop | Needs work | The addition is in the outer loop |
| No `sum()`, formula, string repetition, `while`, lists or your own functions | Pass | None used |

**Test output:** you sent height `4`. Height `1` was not included.

## 6. Suggested Improvements or Corrected Example

The fix in section 4 moves two lines. Everything else in your approach stays the same.

## 7. Concepts to Review

- **Where to reset a total:** before the outer loop gives one total for the whole program; inside the outer loop gives a new total for each row.
- **Indentation:** it decides how often a line runs.

## 8. Final Recommendation

**Revise and resubmit.** Run it with `4` and `1` and check that the output is unchanged.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium |
| Completed | 12 of 35 (Exercises 01, 02, 03 and 05 to 13) |
| Needs revision | Exercises 04, 14 and 15 |
| Demonstrated well | Nested loops with a changing inner range, `end=""` |
| Practice again | Where to reset and update a total; matching required text exactly |
