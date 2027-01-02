# Exercise Feedback: Python Lists, Beginner 07

## 1. Overall Assessment

**Correct. Completed.**

## 2. What You Did Correctly

- `days[0:3]` takes indexes 0, 1 and 2. It stops **before** index 3.
- `days[-2:]` starts two items from the end and continues to the end.
- `days[1:-1]` starts at the second item and stops before the last one.
- Your negative indexes work for any list length, which satisfies requirement 7.
- Your output matches Example 1.

## 3. What Could Be Improved

**Optional:** when a slice starts at the beginning, Python lets you leave out the `0`. Both forms give the same result.

Find:

```python
print(f"First three: {days[0:3]}")
```

Replace with:

```python
print(f"First three: {days[:3]}")
```

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `days` with the seven strings | Pass | Correct values and order |
| 2. Print the first three | Pass | `days[0:3]` |
| 3. Print the last two | Pass | `days[-2:]` |
| 4. Print all except first and last | Pass | `days[1:-1]` |
| 5. Print the whole list afterwards | Pass | Unchanged |
| 6. Use slices for requirements 2 to 4 | Pass | All three are slices |
| 7. Works with a different list | Pass | No dependence on length |
| Output format | Pass | Four lines, matching labels |
| Input and constraints | Pass | No `input()`, loops, functions or list methods |

## 6. Suggested Improvements or Corrected Example

No correction needed.

## 7. Concepts to Review

None. Remember the slicing rule: `start` is included, `stop` is not.

## 8. Final Recommendation

**Ready for the next exercise.**
