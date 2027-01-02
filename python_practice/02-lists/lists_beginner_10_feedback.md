# Exercise Feedback: Python Lists, Beginner 10

## 1. Overall Assessment

**Partially correct. Needs revision.** The output is right for your run, but `points` gets reordered.

## 2. What You Did Correctly

- `int(input("New score: "))` turns the typed text into a number before adding it.
- `append()` adds the score to the end.
- `min()` with `remove()` deletes **one** copy of the lowest score. `remove()` only deletes the first match, so a duplicate stays.
- `points[:2]` and `sum()` are used well.

## 3. What Could Be Improved

Nothing beyond the fix below. Names like `lowest_score` and `total` are clear.

## 4. Errors and Issues

**The order of `points` is changed.**

- **Code:** `points.sort(reverse=True)`
- **What is wrong:** requirement 7 says to show the two highest scores **without changing the order** of `points`.
- **Why it matters:** your output looks correct because nothing printed afterwards depends on the order (a total is the same in any order). But `points` is now `[15, 12, 10]` instead of `[12, 15, 10]`. Any later code that expects the original order would be wrong.
- **How to check:** add a temporary `print(points)` at the very end and compare it with your "Kept scores" line.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `points` with the three integers | Pass | Correct values and order |
| 2. Ask with the exact prompt | Pass | `New score: ` |
| 3. Add the score as an integer | Pass | `int()` then `append()` |
| 4. Print all the scores | Pass | Before removing |
| 5. Remove one copy of the lowest | Pass | `remove(min(...))` |
| 6. Print kept scores in original order | Pass | Printed before sorting |
| 7. Top two without changing the order | Needs work | `sort()` changes `points` itself |
| 8. Print the total | Pass | `sum()` |
| 9. Works with a different list | Pass | No dependence on contents or length |
| Output format | Pass | Matches Example 1 |
| Constraints | Pass | No loops, functions or imports |

## 6. Suggested Correction

In Exercise 08 you used a tool that returns a **new** sorted list. Use it here.

Find:

```python
points.sort(reverse=True)
print(f"Top two: {points[:2]}")
```

Replace with:

```python
ranked = sorted(points, reverse=True)
print(f"Top two: {ranked[:2]}")
```

## 7. Concepts to Review

- **`sort()` and `sorted()`:** `list.sort()` changes the list you have. `sorted(list)` leaves it alone and gives you a new one.

## 8. Final Recommendation

**Revise and resubmit.** Send your code with two runs, as the exercise asks. Try `3` or `7` for the second one.
