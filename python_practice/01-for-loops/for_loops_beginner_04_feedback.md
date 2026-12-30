# Exercise Feedback: For Loops Beginner 04, Training Plan Total

## 1. Overall Assessment

**Partially correct. Needs revision.** Your loop and total are correct. One output line does not match the required format.

## Your Submission

```python
number_of_days = input("Enter number of days: ")

total_distance = 0
day = 1

for km in range(1, int(number_of_days) + 1):
    print(f"Day {day}: {km} km")
    day += 1
    total_distance += km
print(f"Total Distance: {total_distance} km")
```

## 2. What You Did Correctly

- `int(number_of_days)` turns the typed text into a whole number.
- `+ 1` on the stop value makes the loop include the last day.
- `total_distance = 0` is **before** the loop, so the total is not reset on each pass.
- `total_distance += km` is inside the loop, and the final `print()` is after it.

## 3. What Could Be Improved (optional)

`day` and `km` always hold the same number (1 and 1, 2 and 2, and so on), so you are counting the same thing twice. One loop variable can do both jobs. This is not required to pass.

First, **find** this line and delete it:

```python
day = 1
```

Then **find**:

```python
for km in range(1, int(number_of_days) + 1):
    print(f"Day {day}: {km} km")
    day += 1
    total_distance += km
```

**Replace** with:

```python
for day in range(1, int(number_of_days) + 1):
    print(f"Day {day}: {day} km")
    total_distance += day
```

## 4. Errors and Issues

**Capital letter in the final line.** Your program prints `Total Distance:`, but requirement 6 asks for `Total distance:` with a lowercase `d`. Output that must match a format is compared character by character, so capitalization counts.

**Find:**

```python
print(f"Total Distance: {total_distance} km")
```

**Replace** with:

```python
print(f"Total distance: {total_distance} km")
```

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Prompt `Enter number of days: ` | Pass | Matches exactly |
| Convert input to a whole number | Pass | `int()` is used |
| Loop from day 1 to the number, inclusive | Pass | The stop is the number plus 1 |
| Lines in the format `Day N: N km` | Pass | Matches |
| Add to the total inside the loop | Pass | `total_distance += km` |
| `Total distance: T km` once, after the loop | Needs work | Capital `D` |
| No `sum()`, formula, `while`, lists or your own functions | Pass | None used |

**Test output:** you sent the test for `4`. The test for `1` is still needed.

## 6. Suggested Improvements or Corrected Example

The required fix is the one line in section 4. The change in section 3 is your choice.

## 7. Concepts to Review

- **Exact output format:** compare your output with the example, including capital letters, before submitting.
- **Loop variable:** it already counts for you, so check whether a separate counter is needed. In Exercise 02 your counter was useful because the loop variable held kilometers, not the number of stations.

## 8. Final Recommendation

**Revise and resubmit.** Fix the capital letter, run the program with `4` and `1`, and send the code with both outputs.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner |
| Completed | 3 of 35 (Exercises 01 to 03) |
| Needs revision | Exercise 04 |
| Demonstrated well | `range()`, running totals, input conversion, indentation |
| Practice again | Matching output format exactly; avoiding unnecessary counters |
