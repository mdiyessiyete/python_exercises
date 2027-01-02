# Exercise Feedback: Python Lists, Beginner 09

## 1. Overall Assessment

**Partially correct. Needs revision.** `"rest"` ends up in the wrong place.

## 2. What You Did Correctly

- `tasks.insert(0, "exercise")` puts the task at the beginning.
- You called `index("cook")` **after** the first insert, so you got its up-to-date position.
- `tasks.count("study")` counts correctly, and gives 0 if there are none.
- You changed the original list without creating another one.

## 3. What Could Be Improved

**Optional:** using double quotes inside a double-quoted f-string, as in `f"{tasks.count("study")}"`, only works in **Python 3.12 or newer**. Older versions report a syntax error. Single quotes inside work in both.

Find:

```python
print(f"Cook is at index: {tasks.index("cook")}")
print(f"Study sessions: {tasks.count("study")}")
```

Replace with:

```python
print(f"Cook is at index: {tasks.index('cook')}")
print(f"Study sessions: {tasks.count('study')}")
```

## 4. Errors and Issues

**`"rest"` is not immediately before `"cook"`.**

- **Code:** `tasks.insert(cook_index - 1, "rest")`
- **Your output:** `['exercise', 'laundry', 'rest', 'study', 'cook', 'study']`
- **Expected:** `['exercise', 'laundry', 'study', 'rest', 'cook', 'study']`
- **Why:** `insert(i, value)` puts the value **at** index `i`. The item that was at `i`, and everything after it, moves one step right. So the new item is already placed *before* the old one. Subtracting 1 moves it one place too far left.

Your second line shows `4`, which is correct, but it would be 4 with `"rest"` anywhere before `"cook"`. Check the whole list, not only the index.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `tasks` with the four strings | Pass | Correct values and order |
| 2. Insert `"exercise"` at the beginning | Pass | Index 0 |
| 3. Insert `"rest"` immediately before `"cook"` | Needs work | Lands one place too early. The position is correctly looked up, not typed |
| 4. Print the updated list | Pass | It is printed, showing the result of requirement 3 |
| 5. Print the index of `"cook"` now | Pass | Looked up after both inserts |
| 6. Print the count of `"study"` | Pass | `count()` |
| 7. Works with a different list | Needs work | With `["cook", "clean"]`, `"rest"` goes before `"exercise"` |
| Output matches the examples | Needs work | First line differs |
| Input and constraints | Pass | No `input()`, loops, slicing or second list |

## 6. Suggested Correction

Find:

```python
tasks.insert(cook_index - 1, "rest")
```

Replace with:

```python
tasks.insert(cook_index, "rest")
```

## 7. Concepts to Review

- **How `insert()` shifts items:** try writing the indexes under each item on paper, before and after one insert.

## 8. Final Recommendation

**Revise and resubmit.** Run it with your list and with `["cook", "clean"]`, then send your code and output.
