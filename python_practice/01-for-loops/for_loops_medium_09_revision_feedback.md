# Exercise Feedback: For Loops Medium 09 (19 of 35), Running Streak (Revision)

## 1. Overall Assessment

**Correct. Completed.** All the errors from your first version are fixed.

## Your Submission

```python
training_log = input("Enter training log: ")

run_days = 0
rest_days = 0
streak = 0
longest = 0

for entry in training_log:
    if entry == "R":
        run_days += 1
        streak += 1
    elif entry == "X":
        rest_days += 1
        streak = 0

    if longest < streak:
        longest = streak

print(f"Run days: {run_days}")
print(f"Rest days: {rest_days}")
print(f"Longest streak: {longest}")
```

## 2. What You Did Correctly

- `longest` now changes only when `streak` beats it.
- The record check is inside the loop, so a streak at the end of the log is not missed.
- You print `longest`, and the unused `current_streak` lines are gone.
- Each variable now has one job.

## 3. What Could Be Improved

No changes are needed.

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Prompt `Enter training log: ` | Pass | Matches exactly |
| One loop directly over the log | Pass | `for entry in training_log` |
| Count run and rest days | Pass | Both correct |
| Track the current streak | Pass | Grows and resets |
| Track the longest streak | Pass | Updated inside the loop |
| Three result lines in order | Pass | Format matches |
| No `max()`, `.count()`, `.split()`, `while`, lists or your own functions | Pass | None used |

You did not send output, so I traced the code by hand:

| Log | Run days | Rest days | Longest streak |
|---|---|---|---|
| `RRXRRRX` | 5 | 2 | 3 |
| `XRRXRRRR` | 6 | 2 | 4 |
| `XXX` | 0 | 3 | 0 |

All three match the examples.

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

None required. The "best so far" pattern here is the same one you used in Exercise 10, this time looking for the largest value.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Medium Exercise 10 (20 of 35), the last Medium exercise.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium |
| Completed | 15 of 35 (Exercises 01, 02, 03, 05 to 13, 16, 18 and 19) |
| Needs revision | Exercises 04, 14, 15 and 17 |
| Demonstrated well | Tracking a current and a longest value, fixing your own logic errors |
| Practice again | Running all examples and sending the output |
