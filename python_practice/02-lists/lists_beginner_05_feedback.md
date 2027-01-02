# Exercise Feedback: Python Lists, Beginner 05

## 1. Overall Assessment

**Correct. Completed.**

I ran your code with `banana`, `guava` and `Mango`. All three results matched the examples.

## 2. What You Did Correctly

- `if fruit in fruits:` checks the whole list in one line, without looking at each index.
- `append()` is inside the `else` block, so only new fruits are added.
- The two final `print()` lines are **not** indented, so they run in both cases. This is exactly what requirement 5 asks.

## 3. What Could Be Improved

Nothing needed. The code is clear and readable.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `fruits` with the three strings | Pass | Correct values and order |
| 2. Ask with the exact prompt | Pass | Matches, including the space |
| 3. Report an existing fruit and don't add it | Pass | Tested with `banana` |
| 4. Add a new fruit and report it | Pass | Tested with `guava` |
| 5. Print the list and count in both cases | Pass | Both lines are outside `if` / `else` |
| Input: case-sensitive check | Pass | `Mango` was added |
| Output format | Pass | Matches all three examples |
| Constraints | Pass | No loops, functions, slicing or index-by-index checks |

## 6. Suggested Improvements or Corrected Example

No correction needed.

## 7. Concepts to Review

None.

## 8. Final Recommendation

**Ready for the next exercise.** A good habit for later: test every branch of an `if` / `else` yourself. You sent the "already in the list" run, but not the "new fruit" run.
