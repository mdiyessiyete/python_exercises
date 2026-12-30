# Exercise Feedback: For Loops Beginner 01, Lap Counter

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and the output you sent matches the example exactly.

## Your Submission

```python
for lap in range(1, 6):
    print(f"Lap {lap} completed")
print("Workout finished!")
```

## 2. What You Did Correctly

- `range(1, 6)` starts at 1 and stops **before** 6, so `lap` takes the values 1, 2, 3, 4, 5. You avoided both a lap 0 and a missing lap 5.
- The f-string `f"Lap {lap} completed"` puts the current value of the loop variable into each line.
- The name `lap` says what the number means, which is clearer here than `i`.
- The final `print()` is not indented, so it runs once, after the loop has finished.

## 3. What Could Be Improved

Nothing needs to change. The code is short, clear and readable.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Use a `for` loop with `range()` | Pass | `for lap in range(1, 6)` |
| Laps 1 to 5 in order, no lap 0 | Pass | The start is 1 and the stop is 6 |
| Format `Lap N completed` | Pass | Matches exactly |
| `Workout finished!` once, after the loop | Pass | It is outside the loop body |
| Only two `print()` calls | Pass | One inside the loop, one after it |
| No `while` loop | Pass | None used |
| No lists or your own functions | Pass | None used |

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

No review needed. You showed a good grasp of the `range()` start and stop values, the loop variable, and indentation.

**Optional check for yourself** (predict before running): what would change if you indented the last `print()` by four spaces?

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" when you want Beginner Exercise 02.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner |
| Completed | 1 of 35 (Exercise 01) |
| Needs revision | None |
| Demonstrated well | `range(start, stop)`, loop variable, f-strings, indentation |
| Practice again | None so far |
