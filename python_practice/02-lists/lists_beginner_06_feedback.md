# Exercise Feedback: Python Lists, Beginner 06

## 1. Overall Assessment

**Correct. Completed.**

## 2. What You Did Correctly

- `sum()`, `max()` and `min()` each work on the whole list, so no indexing is needed.
- `sum(scores)/len(scores)` is the right formula for an average. Using `len()` means it still works for a list of a different size.
- `:.2f` shows two decimal places, so you get `86.60` and not `86.6`.
- None of these functions change or reorder your list.

## 3. What Could Be Improved

**Optional:** your program adds up the scores twice (once for the total, once for the average). That is perfectly fine for five numbers. Storing the result in a variable such as `total` would avoid repeating yourself and make the average line shorter. Try it yourself if you like.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `scores` with the five integers | Pass | Correct values and order |
| 2. Print the list | Pass | With the `Scores:` label |
| 3. Print the total | Pass | `sum()` |
| 4. Print the highest score | Pass | `max()` |
| 5. Print the lowest score | Pass | `min()` |
| 6. Average with two decimals | Pass | `:.2f` |
| 7. Works with a different list | Pass | Only the list line needs to change |
| Output format | Pass | Five lines, matching labels |
| Input and constraints | Pass | No `input()`, loops, slicing, imports or list changes |

## 6. Suggested Improvements or Corrected Example

No correction needed.

## 7. Concepts to Review

None. For later: with an **empty** list, `max()`, `min()` and the average would all cause errors. This exercise guaranteed at least one score.

## 8. Final Recommendation

**Ready for the next exercise.**
