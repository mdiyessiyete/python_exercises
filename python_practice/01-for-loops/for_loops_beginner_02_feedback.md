# Exercise Feedback: For Loops Beginner 02, Water Station Markers

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches the example exactly.

## Your Submission

```python
stations = 0
for km in range(3, 21, 3):
    print(f"Water station at km {km}")
    stations += 1
print(f"Total stations: {stations}")
```

## 2. What You Did Correctly

- `range(3, 21, 3)` starts at 3, adds 3 each time, and stops before 21, so the last value is 18.
- You let `range()` produce the kilometer marks, with no `if` or multiplication.
- You went beyond the requirement by **counting** the stations instead of typing 6. This is called a *counter* (or *accumulator*): start at 0 before the loop, then add 1 on each pass. If the range changes, the total stays correct.
- `stations = 0` is before the loop and the final `print()` is after it. Both positions matter.
- `km` and `stations` are clear names.

## 3. What Could Be Improved

No changes are needed.

A point worth knowing: any stop value from 19 to 21 gives the same output here, because the next value after 18 is 21, and the stop value is never included.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Use a `for` loop with `range()` | Pass | `for km in range(3, 21, 3)` |
| 3 to 18 inclusive, increasing | Pass | Produces 3, 6, 9, 12, 15, 18 |
| Format `Water station at km N` | Pass | Matches exactly |
| Step value, no `if` or multiplication | Pass | The step is 3 |
| `Total stations: 6` once, after the loop | Pass | The counter reaches 6 |
| Only two `print()` calls | Pass | One inside, one after |
| No `while`, lists or your own functions | Pass | None used |

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

None required.

**Optional check for yourself** (predict before running): what would the total be if `stations = 0` were moved inside the loop, as its first line?

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Beginner Exercise 03.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner |
| Completed | 2 of 35 (Exercises 01 and 02) |
| Needs revision | None |
| Demonstrated well | `range()` with start, stop and step; loop variable; f-strings; indentation; counters |
| Practice again | None so far |
