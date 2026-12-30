# Exercise Feedback: For Loops Beginner 03, Race Countdown

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches the example exactly.

## Your Submission

```python
for number in range(10, 0, -1):
    print(f"Starting in {number}...")
print("Go!")
```

## 2. What You Did Correctly

- The step `-1` makes `range()` count downward from 10.
- The stop value `0` is not included, so the last number is 1. This is the same rule as when counting up: the loop stops **before** reaching the stop value.
- The f-string places `...` right after the number with no extra space.
- `print("Go!")` is outside the loop, so it runs once after the countdown.

## 3. What Could Be Improved

No changes are needed.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Use a `for` loop with `range()` | Pass | `range(10, 0, -1)` |
| 10 down to 1, no 0 | Pass | Start is 10, stop is 0 |
| Format `Starting in N...` | Pass | Matches exactly |
| No subtracting inside the loop | Pass | `range()` produces the decreasing numbers |
| `Go!` once, after the loop | Pass | Not indented |
| Only two `print()` calls | Pass | One inside, one after |
| No `reversed()`, `while`, lists or your own functions | Pass | None used |

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

None required.

**Optional check for yourself** (predict before running): what would `range(10, 0)` print, without the `-1`?

If you loop over it: for i in range(10, 0): print(i) prints nothing, because the default step is +1 and you're already past the stop, so the range is empty. list(range(10, 0)) gives [].

The one catch is that print(range(10, 0)) shows range(10, 0), since it prints the range object rather than its contents.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Beginner Exercise 04.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner |
| Completed | 3 of 35 (Exercises 01 to 03) |
| Needs revision | None |
| Demonstrated well | `range()` counting up, by steps and downward; loop variable; f-strings; indentation; counters |
| Practice again | None so far |
