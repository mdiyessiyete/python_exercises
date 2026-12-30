# Exercise Feedback: For Loops Beginner 07, Lap Time Logger

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches Example 1.

## Your Submission

```python
laps = int(input("Enter number of laps: "))

total_time = 0
for lap in range(1, laps + 1):
    time = int(input(f"Time for lap {lap} in seconds: "))
    total_time += time
print(f"Total time: {total_time} seconds")
```

## 2. What You Did Correctly

- You converted each input with `int()` right where you read it.
- `total_time = 0` is before the loop, so earlier lap times are not lost.
- `input()` is inside the loop, so the program asks once per lap.
- You added each `time` to the total before the next pass replaced it. One variable was enough for any number of laps.
- `range(1, laps + 1)` gives lap numbers that start at 1 and include the last lap.

## 3. What Could Be Improved

No changes are needed.

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Lap count prompt | Pass | Matches exactly |
| `for` loop with `range()`, once per lap | Pass | Repeats `laps` times |
| Lap time prompt with lap number from 1 | Pass | Matches exactly |
| Convert all inputs to whole numbers | Pass | `int()` on both |
| Add each time to a total inside the loop | Pass | `total_time += time` |
| `Total time: T seconds` once, after the loop | Pass | Not indented |
| No `sum()`, `while`, lists or your own functions | Pass | None used |
| No separate variable for each lap | Pass | `time` is reused |

You did not send the output for Example 2. From reading the code, it will produce the expected lines.

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

None required.

**Optional check for yourself** (predict before running): what would the total be if `total_time = 0` were the first line inside the loop?

It restarts at 0 on every iteration, so earlier values are thrown away. After the loop, `total_time` holds **only the last item's time**, not the sum.

For example, with times `5, 10, 20`:

```python
for t in [5, 10, 20]:
    total_time = 0
    total_time += t
print(total_time)  # 20, not 35
```
Moving `total_time = 0` above the loop gives 35. Also, if the list were empty, the version above would raise a `NameError` at the `print`, because `total_time` would never be created.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Beginner Exercise 08.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner |
| Completed | 6 of 35 (Exercises 01, 02, 03, 05, 06 and 07) |
| Needs revision | Exercise 04 |
| Demonstrated well | `range()`, looping over a string, running totals, input inside a loop, converting input once |
| Practice again | Nothing new from this exercise |
