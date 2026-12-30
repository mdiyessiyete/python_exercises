# Exercise Feedback: For Loops Beginner 06, Split Time Table

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches Example 1.

## Your Submission

```python
pace = input("Enter pace in minutes per km: ")
distance = input("Enter distance in km: ")

for km in range(1, int(distance) + 1):
    time = km * int(pace)
    print(f"Km {km}: {time} min")
print(f"Finish time: {time} min")
```

## 2. What You Did Correctly

- Both inputs are converted with `int()` before being used in calculations.
- `int(distance) + 1` includes the last kilometer.
- `km * int(pace)` uses the loop variable, so each pass gives a new time.
- The final `print()` is outside the loop.

## 3. What Could Be Improved (optional)

**Convert each input once, where you read it.** Then you never have to remember that `pace` and `distance` are still text.

**Find:**

```python
pace = input("Enter pace in minutes per km: ")
distance = input("Enter distance in km: ")
```

**Replace** with:

```python
pace = int(input("Enter pace in minutes per km: "))
distance = int(input("Enter distance in km: "))
```

**Find:**

```python
for km in range(1, int(distance) + 1):
    time = km * int(pace)
```

**Replace** with:

```python
for km in range(1, distance + 1):
    time = km * pace
```

**Calculate the finish time directly.** Your last line uses the value `time` had on the final pass. That is correct here, because the distance is at least 1. If the loop ran zero times, `time` would never be created and Python would stop with a `NameError`. Apply this one only after the two changes above.

**Find:**

```python
print(f"Finish time: {time} min")
```

**Replace** with:

```python
print(f"Finish time: {distance * pace} min")
```

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Pace prompt | Pass | Matches exactly |
| Distance prompt, asked second | Pass | Matches exactly |
| Convert both inputs to whole numbers | Pass | `int()` is used on both |
| Loop from 1 to the distance, inclusive | Pass | The stop is the distance plus 1 |
| `Km N: T min` on each line | Pass | Matches |
| `Finish time: F min` once, after the loop | Pass | Shows the last calculated time |
| No `while`, lists or your own functions | Pass | None used |

You did not send the output for Example 2. From reading the code, it will produce the expected lines.

## 6. Suggested Improvements or Corrected Example

No correction is required. The changes in section 3 are your choice.

## 7. Concepts to Review

- **A variable created inside a loop** still exists after the loop, holding its last value, but only if the loop ran at least once.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Beginner Exercise 07.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner |
| Completed | 5 of 35 (Exercises 01, 02, 03, 05 and 06) |
| Needs revision | Exercise 04 |
| Demonstrated well | `range()`, looping over a string, calculations with the loop variable, exact output format |
| Practice again | Converting input once; knowing what a variable holds after a loop |
