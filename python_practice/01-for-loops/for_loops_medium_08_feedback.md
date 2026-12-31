# Exercise Feedback: For Loops Medium 08 (18 of 35), Factor Finder

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches Example 1.

## Your Submission

```python
number = int(input("Enter a number: "))

no_of_factors = 0
sum_of_factors = 0

for n in range(1, number + 1):
    if number % n == 0:
        print(f"Factor: {n}")
        no_of_factors += 1
        sum_of_factors += n

print(f"Number of factors: {no_of_factors}")
print(f"Sum of factors: {sum_of_factors}")

if no_of_factors != 2:
    print("Not prime")
else:
    print("Prime")
```

## 2. What You Did Correctly

- `range(1, number + 1)` checks every candidate, including the number itself.
- `number % n == 0` is true only when `n` divides the number exactly.
- The count and the sum change only when a factor is found.
- You decided about primes from the count you already had, with no second loop.
- `no_of_factors != 2` also handles the number 1, which has one factor, without a special case.
- The decision is after the loop, when the count is complete.

## 3. What Could Be Improved

No changes are needed.

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Prompt and whole number conversion | Pass | Matches exactly |
| Check 1 to the number, inclusive | Pass | Correct range |
| `Factor: F` in increasing order | Pass | Matches |
| Count and sum inside the loop | Pass | Both under the `if` |
| Two summary lines in order | Pass | Format matches |
| `Prime` or `Not prime` | Pass | Correct for 12, 7 and 1 |
| One loop; no `sum()`, `len()`, `while`, lists or your own functions | Pass | None used |

You did not send the outputs for Examples 2 and 3. From reading the code, 7 gives `Prime` and 1 gives `Not prime`.

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

None required.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Medium Exercise 09 (19 of 35).

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium |
| Completed | 14 of 35 (Exercises 01, 02, 03, 05 to 13, 16 and 18) |
| Needs revision | Exercises 04, 14, 15 and 17 |
| Demonstrated well | `%`, counting and summing under a condition, drawing a conclusion after a loop |
| Practice again | Nothing new from this exercise |
