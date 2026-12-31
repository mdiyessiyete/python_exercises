# Exercise Feedback: For Loops Medium 06 (16 of 35), Weekly Mileage

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches Example 1.

## Your Submission

```python
weeks = int(input("Enter number of weeks: "))
runs = int(input("Enter runs per week: "))

grand_total = 0
for week in range(1, weeks + 1):
    weekly_total = 0
    for run in range(1, runs + 1):
        distance = int(input(f"Week {week}, run {run} distance in km: "))
        weekly_total += distance
        grand_total += distance
    print(f"Week {week} total: {weekly_total} km")
print(f"Grand total: {grand_total} km")
```

## 2. What You Did Correctly

- `grand_total = 0` is before both loops, so it keeps growing for the whole program.
- `weekly_total = 0` is inside the outer loop, so each week starts fresh. This is the point that needed work in Exercise 15, and you got it right here.
- Both totals are updated inside the inner loop, once per run.
- Each indentation level is right: the week total prints once per week, and the grand total once at the end.
- `weekly_total` and `grand_total` make the difference between the two totals clear.

## 3. What Could Be Improved

No changes are needed.

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Two opening prompts, converted to whole numbers | Pass | Match exactly |
| Outer loop for weeks, inner loop for runs | Pass | Correctly nested |
| Distance prompt with week and run from 1 | Pass | Matches exactly |
| Both totals updated in the inner loop | Pass | One line for each |
| `Week W total: X km` for that week only | Pass | Total resets each week |
| `Grand total: G km` once, at the end | Pass | Not indented |
| No `sum()`, `while`, lists or your own functions | Pass | None used |

You did not send the output for Example 2. From reading the code, it will produce the expected lines.

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

None required.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Medium Exercise 07 (17 of 35).

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium |
| Completed | 13 of 35 (Exercises 01, 02, 03, 05 to 13 and 16) |
| Needs revision | Exercises 04, 14 and 15 |
| Demonstrated well | Nested loops, group totals and overall totals |
| Practice again | Matching required text exactly |
