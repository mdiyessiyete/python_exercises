# Exercise Feedback: For Loops Medium 01 (11 of 35), Training Calendar

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement. Your output for 21 days is correct: 6 speed days (30 km) and 12 easy days (36 km) make 66 km, with 3 rest days.

## Your Submission

```python
days = int(input("Enter number of days: "))

total_distance = 0
total_rest_days = 0

for day in range(1, days + 1):
    if day % 3 == 0 and day % 7 == 0:
        print(f"Day {day}: Rest")
        total_rest_days += 1
    elif day % 3 == 0:
        print(f"Day {day}: Speed 5 km")
        total_distance += 5
    elif day % 7 == 0:
        print(f"Day {day}: Rest")
        total_rest_days += 1
    else:
        print(f"Day {day}: Easy 3 km")
        total_distance += 3

print(f"Total distance: {total_distance} km")
print(f"Rest days: {total_rest_days}")
```

## 2. What You Did Correctly

- You checked the "both 3 and 7" case **before** the "3 only" case, so day 21 is a rest day and not a speed day.
- `if` / `elif` / `else` guarantees exactly one activity per day.
- You kept two separate accumulators and updated each only in the right branches.
- Both start before the loop, and both summary lines come after it.

## 3. What Could Be Improved (optional)

Your first branch and your `elif day % 7 == 0` branch do exactly the same thing. The rule is that **any** day divisible by 7 is a rest day, whether or not it also divides by 3. If you check 7 first, one branch covers both cases. Repeated code is worth removing because a later change would have to be made in two places.

**Find:**

```python
    if day % 3 == 0 and day % 7 == 0:
        print(f"Day {day}: Rest")
        total_rest_days += 1
    elif day % 3 == 0:
        print(f"Day {day}: Speed 5 km")
        total_distance += 5
    elif day % 7 == 0:
        print(f"Day {day}: Rest")
        total_rest_days += 1
    else:
```

**Replace** with:

```python
    if day % 7 == 0:
        print(f"Day {day}: Rest")
        total_rest_days += 1
    elif day % 3 == 0:
        print(f"Day {day}: Speed 5 km")
        total_distance += 5
    else:
```

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Prompt and whole number conversion | Pass | Matches exactly |
| Loop from day 1 to the number, inclusive | Pass | `range(1, days + 1)` |
| Rest, speed and easy rules | Pass | Lines and distances match |
| Day divisible by 3 and 7 is rest | Pass | Day 21 shows `Rest` |
| Running total and rest day count | Pass | 66 km and 3 for 21 days |
| Summary lines in order, once each | Pass | After the loop |
| No `sum()`, `while`, lists or your own functions | Pass | None used |

You did not send the outputs for `7` and `2`. From reading the code, both will match the examples.

## 6. Suggested Improvements or Corrected Example

No correction is required. The change in section 3 is your choice.

## 7. Concepts to Review

- **Order of conditions:** Python runs only the first branch that is true. Putting the rule that wins first often makes a combined condition unnecessary.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Medium Exercise 02 (12 of 35).

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium |
| Completed | 10 of 35 (Exercises 01, 02, 03 and 05 to 11) |
| Needs revision | Exercise 04 |
| Demonstrated well | `range()`, accumulators, counting, `if` / `elif` / `else` in a loop, the `%` operator |
| Practice again | Ordering conditions to avoid repeated branches |
