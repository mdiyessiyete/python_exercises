# Exercise Feedback: Python Lists, Medium 03 (Revision)

## 1. Overall Assessment

**Correct. Completed.**

I ran your logic on both examples, the `pen` / `bag` test, and two items both named `pen`. All four gave the right results.

## 2. What You Did Correctly

- Both loops now use positions with `range(len(items))`, so repeated names no longer cause problems.
- You filled in the search yourself: `max(line_totals)` finds the biggest value, and `line_totals.index(...)` finds its position.
- `index()` returns the **first** match, which is exactly the tie rule in requirement 5.
- Using that position in `items` connects the two parallel lists.

## 3. What Could Be Improved

Nothing required. Your variable names are clear.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create the three lists | Pass | Correct data |
| 2. Build `line_totals` | Pass | Loops over positions |
| 3. Print each name and total | Pass | Same position for both lists |
| 4. Print `line_totals` and grand total | Pass | Correct |
| 5. Report the biggest line, first if tied | Pass | Tested with a tie |
| 6. Works with different data | Pass | Including repeated names |
| Output format | Pass | Matches the examples |
| Input and constraints | Pass | No disallowed features |

## 6. Suggested Improvements or Corrected Example

No correction needed.

## 7. Concepts to Review

None. One habit to build: choose test data where the answer is **not** the first item.

## 8. Final Recommendation

**Ready for the next exercise.**
