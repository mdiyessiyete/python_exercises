# Exercise Feedback: Python Lists, Medium 01

## 1. Overall Assessment

**Correct. Completed.**

Your output matches Example 1. I also ran your code with `[50, 74]`, and it matched Example 2.

## 2. What You Did Correctly

- Two empty lists, then a loop that `append()`s each score to one of them. This keeps the original order and leaves `scores` unchanged.
- `score >= 75` correctly counts exactly 75 as passing.
- You checked for an empty `passed` list **before** dividing. Without that, dividing by `len(passed)` would crash with a `ZeroDivisionError`.

## 3. What Could Be Improved

**Optional:** `pass_count` always holds the same number as `len(passed)`, so you don't need to keep it yourself. Using `len(passed)` means one less variable that could get out of step.

Find:

```python
print(f"Pass count: {pass_count} of {len(scores)}")
```

Replace with:

```python
print(f"Pass count: {len(passed)} of {len(scores)}")
```

If you make this change, also delete the `pass_count = 0` and `pass_count += 1` lines.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `scores` with the six integers | Pass | Correct values and order |
| 2. Build `passed` and `failed` in original order | Pass | Loop with `append()` |
| 3. Do not change `scores` | Pass | Only read |
| 4. Print `passed`, then `failed` | Pass | Correct order |
| 5. Print pass count out of total | Pass | `4 of 6` |
| 6. Average of passing scores, two decimals | Pass | `84.50` |
| 7. `N/A` when nobody passed | Pass | Tested |
| 8. Works with a different list | Pass | Only the list line needs to change |
| Output format | Pass | Four lines, matching labels |
| Input and constraints | Pass | No `input()`, comprehensions, functions or imports |

## 6. Suggested Improvements or Corrected Example

No correction needed.

## 7. Concepts to Review

None. A small tip: `if passed:` is a shorter way to ask "is this list not empty?". Your `len(passed) == 0` check is just as correct.

## 8. Final Recommendation

**Ready for the next exercise.** Run both test cases yourself next time, since the exercise asked for two runs.
