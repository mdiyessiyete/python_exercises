# Exercise Feedback: Python Lists, Beginner 08

## 1. Overall Assessment

**Partially correct. Needs revision** (one missing space).

## 2. What You Did Correctly

- `ranked = sorted(times)` makes a **new** sorted list and leaves `times` as it was.
- `times.sort(reverse=True)` sorts `times` **itself**, from largest to smallest. You did not assign its result to a variable, which is right because `sort()` returns `None` (Python's "no value").
- You sorted `times` only *after* printing the original, so the order of your lines is correct.
- `ranked[:2]` takes the two smallest times, using the shorthand slice.

## 3. What Could Be Improved

Nothing else.

## 4. Errors and Issues

**Missing space in the first line.**

- **Code:** `print(f"Original:{times}")`
- **What happens:** it shows `Original:[42, 37, 51, 33, 46]`.
- **Expected:** `Original: [42, 37, 51, 33, 46]`
- **Why:** inside an f-string, spaces are printed exactly as you type them.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `times` with the five integers | Pass | Correct values and order |
| 2. Create `ranked` without changing `times` | Pass | `sorted()` |
| 3. Print `times`, then `ranked` | Pass | Correct order |
| 4. Print the two smallest from `ranked` | Pass | `ranked[:2]` |
| 5. Sort `times` itself, largest first | Pass | `sort(reverse=True)` |
| 6. Print `times` again | Pass | After sorting |
| 7. Works with a different list | Pass | Only the list line needs to change |
| Output: four lines in the shown format | Needs work | Space missing after `Original:` |
| Input and constraints | Pass | No `input()`, loops, functions or imports |

## 6. Suggested Correction

Find:

```python
print(f"Original:{times}")
```

Replace with:

```python
print(f"Original: {times}")
```

## 7. Concepts to Review

No list concepts. Just compare your output with the example, character by character, before submitting.

## 8. Final Recommendation

**Revise and resubmit.** Make the change, run the program, and send the output too.
