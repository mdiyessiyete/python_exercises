# Exercise Feedback: Python Lists, Beginner 10 (Revision)

## 1. Overall Assessment

**Correct. Completed.**

I ran your code with `10`, `3` and `7`. All three results matched the examples.

## 2. What You Did Correctly

- `sorted(points, reverse=True)[:2]` makes a sorted **copy** and takes its first two items, so `points` keeps its order.
- Storing the result in `top_two` keeps the `print()` line easy to read.

## 3. What Could Be Improved

Nothing needed.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `points` with the three integers | Pass | Correct values and order |
| 2. Ask with the exact prompt | Pass | `New score: ` |
| 3. Add the score as an integer | Pass | `int()` then `append()` |
| 4. Print all the scores | Pass | Before removing |
| 5. Remove one copy of the lowest | Pass | Tested with a duplicate (`7`) |
| 6. Print kept scores in original order | Pass | Order preserved |
| 7. Top two without changing the order | Pass | `sorted()` |
| 8. Print the total | Pass | `sum()` |
| 9. Works with a different list | Pass | No dependence on contents or length |
| Output format | Pass | Matches all three examples |
| Constraints | Pass | No loops, functions or imports |

## 6. Suggested Improvements or Corrected Example

No correction needed.

## 7. Concepts to Review

None for this exercise. The exercise asked for two runs and you sent one, so remember to test more than one input yourself.

## 8. Final Recommendation

**Ready for the next exercise:** Medium 01.

---

# Beginner Level Summary

**Completed:** 10 of 10. **Skipped or needing revision:** none.

**Demonstrated well**

- Indexing, including negative indexes
- Changing, adding, inserting and removing items
- Membership checks with `in`
- Slicing
- `len()`, `sum()`, `max()`, `min()`
- f-strings

**Keep practising**

- `sort()` versus `sorted()` (Exercise 10)
- Where `insert()` places an item (Exercise 09)
- Matching the required output exactly (Exercises 01 and 08)
- Testing more than one case before submitting
