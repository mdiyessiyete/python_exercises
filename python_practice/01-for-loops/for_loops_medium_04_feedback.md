# Exercise Feedback: For Loops Medium 04 (14 of 35), Interval Workout

## 1. Overall Assessment

**Partially correct. Needs revision.** Your nested loops, rest lines and total are correct. The first prompt has the wrong word.

## Your Submission

```python
sets = int(input("Enter number of reps: "))
reps = int(input("Enter reps per set: "))
distance = int(input("Enter distance per rep in meters: "))

total_distance = 0
for set in range(1, sets + 1):
    for rep in range(1, reps + 1):
        print(f"Set {set}, Rep {rep}: {distance} m")
        total_distance += distance
    if set != sets:
        print("Rest")
print(f"Total distance: {total_distance} m")
```

## 2. What You Did Correctly

- The inner loop runs completely for each set, and `rep` starts again at 1 each time.
- The `if` for `Rest` is indented under the outer loop only, so it runs once per set.
- `if set != sets` skips the rest after the last set.
- `total_distance += distance` is in the inner loop, so it adds once per rep.
- `total_distance = 0` is before both loops, so it is not reset between sets.

## 3. What Could Be Improved (optional)

`set` is already the name of a built-in Python tool (it creates a collection called a *set*). Using it as your variable name hides the built-in one for the rest of the program. It causes no problem here, but a name such as `set_number` avoids surprises later.

**Find:**

```python
for set in range(1, sets + 1):
    for rep in range(1, reps + 1):
        print(f"Set {set}, Rep {rep}: {distance} m")
        total_distance += distance
    if set != sets:
```

**Replace** with:

```python
for set_number in range(1, sets + 1):
    for rep in range(1, reps + 1):
        print(f"Set {set_number}, Rep {rep}: {distance} m")
        total_distance += distance
    if set_number != sets:
```

## 4. Errors and Issues

**Wrong first prompt.** Your program asks `Enter number of reps: ` but stores the answer in `sets`. A user would think they are entering reps, and the program would treat that number as sets.

**Find:**

```python
sets = int(input("Enter number of reps: "))
```

**Replace** with:

```python
sets = int(input("Enter number of sets: "))
```

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Three prompts, in order, converted to whole numbers | Needs work | The first prompt says `reps` instead of `sets` |
| Outer loop for sets, inner loop for reps | Pass | Correctly nested |
| `Set S, Rep R: D m` for each rep | Pass | Matches |
| `Rest` between sets only | Pass | Skipped after the last set |
| Running total, added once per rep | Pass | In the inner loop |
| `Total distance: T m` once, after both loops | Pass | Not indented |
| No multiplication formula, `sum()`, `while`, lists or your own functions | Pass | None used |

**Test output:** what you sent starts at the third prompt and appears to use 3 sets of 2 reps, which works correctly. The outputs for the two examples were not included.

## 6. Suggested Improvements or Corrected Example

The required fix is the one line in section 4. The rename in section 3 is your choice.

## 7. Concepts to Review

- **Exact prompt text:** as in Exercise 04, compare each string with the requirements before submitting. Running your program and reading the first prompt aloud would catch this.

## 8. Final Recommendation

**Revise and resubmit.** Fix the first prompt, run both examples, and send the code with the full output.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium |
| Completed | 12 of 35 (Exercises 01, 02, 03 and 05 to 13) |
| Needs revision | Exercises 04 and 14 |
| Demonstrated well | Nested loops, skipping an action on the last pass, running totals |
| Practice again | Matching required text exactly |
