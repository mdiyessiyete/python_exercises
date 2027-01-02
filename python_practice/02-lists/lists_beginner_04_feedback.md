# Exercise Feedback: Python Lists, Beginner 04

## 1. Overall Assessment

**Correct. Completed.**

## 2. What You Did Correctly

- `queue.remove("Ben")` removes by **value**, so you don't need to know where Ben is.
- `queue.pop()` with nothing inside the brackets removes the **last** item and gives it back. You saved that result and printed it.
- You printed the starting queue before removing anyone.
- Nothing depends on the queue's length, so it works with other queues that fit requirement 8.

## 3. What Could Be Improved

**Optional:** `last_item` is clear, but a name that says what the value *means* is even easier to read.

Find:

```python
last_item = queue.pop()
print(f"Left from the end: {last_item}")
```

Replace with:

```python
left_person = queue.pop()
print(f"Left from the end: {left_person}")
```

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `queue` with the four names | Pass | Correct values and order |
| 2. Print the starting queue | Pass | Printed before any changes |
| 3. Remove `"Ben"` by name | Pass | `remove()` |
| 4. Remove the last item and store it | Pass | `pop()` |
| 5. Print the removed name from the variable | Pass | `{last_item}` |
| 6. Print the remaining queue | Pass | After both removals |
| 7. Print how many are left | Pass | Uses `len()` |
| 8. Works with a different queue | Pass | Only the list line needs to change |
| Output format | Pass | Four lines, matching labels |
| Input and constraints | Pass | No `input()`, loops, slicing, `del` or second list |

## 6. Suggested Improvements or Corrected Example

No correction needed. The rename above is optional.

## 7. Concepts to Review

None. To remember for later: `remove()` deletes only the **first** match, and it causes an error if the value isn't in the list. This exercise guaranteed that `"Ben"` was there exactly once.

## 8. Final Recommendation

**Ready for the next exercise.**
