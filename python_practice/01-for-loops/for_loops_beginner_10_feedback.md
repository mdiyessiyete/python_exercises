# Exercise Feedback: For Loops Beginner 10, Fastest Lap

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches Example 1. There is one unnecessary `if` you can remove.

## Your Submission

```python
laps = int(input("Enter number of laps: "))

fastest_time = None
fastest_lap = None

for lap in range(1, laps + 1):
    time = int(input(f"Time for lap {lap} in seconds: "))
    if fastest_time is None or time < fastest_time:
        fastest_time = time
        if fastest_lap != lap:
            fastest_lap = lap

print(f"Fastest lap: lap {fastest_lap} at {fastest_time} seconds")
```

## 2. What You Did Correctly

- Starting with `None` (meaning "no value yet") is a good choice. There is no maximum lap time, so any starting number you made up could be too small.
- `fastest_time is None or time < fastest_time` accepts the first lap automatically. When the first part is true, Python does not check the second, so it never compares a number with `None`.
- `<` rather than `<=` keeps the earlier lap on a tie. Your output shows lap 2, not lap 4.
- You save the time and the lap number together, so they always match.

## 3. What Could Be Improved (optional)

`if fastest_lap != lap:` is always true. `lap` is a new number on every pass, so `fastest_lap` cannot already be equal to it. The check does nothing and makes a reader wonder why it is there.

**Find:**

```python
        if fastest_lap != lap:
            fastest_lap = lap
```

**Replace** with:

```python
        fastest_lap = lap
```

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Lap count prompt | Pass | Matches exactly |
| `for` loop with `range()`, once per lap | Pass | Repeats `laps` times |
| Lap time prompt with `N` from 1 | Pass | Matches exactly |
| Convert all inputs to whole numbers | Pass | `int()` on both |
| Find the smallest time | Pass | Uses `<` |
| Earlier lap wins a tie | Pass | An equal time does not replace it |
| Result line once, after the loop | Pass | Format matches |
| No `min()`, `sorted()`, `while`, lists or your own functions | Pass | None used |

You did not send the output for Example 2. From reading the code, it will report lap 1 at 5000 seconds.

## 6. Suggested Improvements or Corrected Example

No correction is required. The change in section 3 is your choice.

## 7. Concepts to Review

- **What can change between passes:** before adding a check inside a loop, ask whether it could ever be false.

## 8. Final Recommendation

**Ready for the Medium level.** Say "next" for Medium Exercise 01 (Exercise 11 of 35).

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner set finished, moving to Medium |
| Completed | 9 of 35 (Exercises 01, 02, 03 and 05 to 10) |
| Needs revision | Exercise 04 |
| Demonstrated well | `range()`, looping over a string, running totals, counting, `if` / `else` in a loop, tracking the best value |
| Practice again | Avoiding unnecessary checks and counters |
