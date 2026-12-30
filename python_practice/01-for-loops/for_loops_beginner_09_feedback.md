# Exercise Feedback: For Loops Beginner 09, Pace Check

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches Example 1.

## Your Submission

```python
target_time = int(input("Enter target time in seconds: "))
laps = int(input("Enter number of laps: "))


laps_on_target = 0

for lap in range(1, laps + 1):
    time_lap = int(input(f"Time for lap {lap} in seconds: "))
    if time_lap <= target_time:
        print("On target")
        laps_on_target += 1
    else:
        print("Too slow")
print(f"Laps on target: {laps_on_target} of {laps}")
```

## 2. What You Did Correctly

- `<=` counts a lap that exactly equals the target. Your lap 3 (100 against a target of 100) shows this boundary works.
- `else` covers every other case, so each lap gets exactly one message.
- `laps_on_target += 1` is inside the `if` branch only, so slow laps are not counted.
- The counter starts before the loop and the summary is printed after it.
- `target_time` and `laps_on_target` clearly say what they hold.

## 3. What Could Be Improved

No changes are needed.

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Target prompt | Pass | Matches exactly |
| Lap count prompt, asked second | Pass | Matches exactly |
| `for` loop with `range()`, once per lap | Pass | Repeats `laps` times |
| Lap time prompt with `N` from 1 | Pass | Matches exactly |
| Convert all inputs to whole numbers | Pass | `int()` on all three |
| `if` / `else` with the two messages | Pass | Uses `<=` |
| Count laps on target | Pass | `laps_on_target += 1` |
| Summary once, after the loop | Pass | Format matches |
| No `while`, lists or your own functions | Pass | None used |

You did not send the output for Example 2. From reading the code, it will produce the expected lines.

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

None required.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Beginner Exercise 10, the last Beginner exercise.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner |
| Completed | 8 of 35 (Exercises 01, 02, 03 and 05 to 09) |
| Needs revision | Exercise 04 |
| Demonstrated well | `range()`, looping over a string, running totals, counting, `if` / `else` inside a loop, boundary conditions |
| Practice again | Nothing new from this exercise |
