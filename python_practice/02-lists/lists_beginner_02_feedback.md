# Exercise Feedback: Python Lists, Beginner 02

## 1. Overall Assessment

**Correct. Completed.**

## 2. What You Did Correctly

- `colors[0] = "pink"` and `colors[-1] = "black"` change items inside the existing list, which works because lists are **mutable**.
- Using `-1` means the last item is replaced whatever the list's length.
- You printed `Before:` *before* the changes and `After:` *after* them. Python runs lines from top to bottom, so order matters here.
- `len(colors)` counts the items for you.

## 3. What Could Be Improved

Nothing required. A blank line before and after the two assignment lines could separate the "show", "change" and "show again" steps. This is purely optional.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `colors` with the four strings | Pass | Correct values and order |
| 2. Print the list before changes | Pass | Printed first |
| 3. Replace the first item with `"pink"` | Pass | Index 0 |
| 4. Replace the last item with `"black"` | Pass | Index -1 |
| 5. Print the changed list | Pass | Printed after both changes |
| 6. Print the number of items | Pass | Uses `len()` |
| 7. Change the existing list | Pass | Only individual items are reassigned |
| 8. Works with a different list | Pass | No dependence on contents or length |
| Output: three lines in the shown format | Pass | Labels and order match |
| Input and constraints | Pass | No `input()`, loops, functions, slicing or list methods |

## 6. Suggested Improvements or Corrected Example

No correction needed.

## 7. Concepts to Review

None.

## 8. Final Recommendation

**Ready for the next exercise.**
