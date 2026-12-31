# Exercise Feedback: For Loops Medium 03 (13 of 35), Split Analyzer

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches Example 1.

## Your Submission

```python
laps = int(input("Enter number of laps: "))

first_half = 0
second_half = 0

for lap in range(1, laps + 1):
    half = laps // 2
    time = int(input(f"Time for lap {lap} in seconds: "))

    if lap <= half:
        first_half += time
    else:
        second_half += time

print(f"First half: {first_half} seconds")
print(f"Second half: {second_half} seconds")

if second_half < first_half:
    print("Negative split")
elif second_half > first_half:
    print("Positive split")
else:
    print("Even split")
```

## 2. What You Did Correctly

- `lap <= half` puts the middle lap in the right place. With 4 laps, `half` is 2, so laps 1 and 2 are first and laps 3 and 4 are second.
- `laps // 2` gives a whole number.
- One loop fills both totals.
- The comparison is after the loop, when both totals are complete.
- `if` / `elif` / `else` prints exactly one result.

## 3. What Could Be Improved (optional)

`half = laps // 2` is calculated again on every pass, although `laps` never changes inside the loop. Calculating it once, before the loop, shows the reader that it is a fixed value.

**Find:**

```python
for lap in range(1, laps + 1):
    half = laps // 2
    time = int(input(f"Time for lap {lap} in seconds: "))
```

**Replace** with:

```python
half = laps // 2

for lap in range(1, laps + 1):
    time = int(input(f"Time for lap {lap} in seconds: "))
```

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Lap count prompt | Pass | Matches exactly |
| One loop, lap prompt with `N` from 1 | Pass | Matches exactly |
| Convert all inputs to whole numbers | Pass | `int()` on both |
| First and second half totals | Pass | Split with `lap <= half` |
| Two total lines in order | Pass | After the loop |
| Exactly one result line | Pass | All three cases are covered |
| Only one loop; no `sum()`, `while`, lists or your own functions | Pass | None used |

You did not send the output for Example 2 or your own positive split test. From reading the code, the even and positive cases are handled correctly.

## 6. Suggested Improvements or Corrected Example

No correction is required. The change in section 3 is your choice.

## 7. Concepts to Review

- **Values that do not change in a loop:** calculate them once, before the loop.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Medium Exercise 04 (14 of 35).

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium |
| Completed | 12 of 35 (Exercises 01, 02, 03 and 05 to 13) |
| Needs revision | Exercise 04 |
| Demonstrated well | Splitting values between accumulators, `//`, comparing totals after a loop |
| Practice again | Keeping unchanging calculations outside the loop |
