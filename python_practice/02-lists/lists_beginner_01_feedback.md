# Exercise Feedback: Python Lists, Beginner 01

## 1. Overall Assessment

**Partially correct. Needs revision.**

Your list work is correct. The output is missing the text labels shown in the examples.

## 2. What You Did Correctly

- `groceries` has the four required strings in the right order.
- `len(groceries)` counts the items for you, so the number stays right if the list changes.
- `groceries[0]` and `groceries[1]` get the first and second items. Positions (**indexes**) start at 0.
- `groceries[-1]` is a very good choice for the last item. A negative index counts from the end, so it works for a list of any length.

## 3. What Could Be Improved

No optional changes are needed. The code is clear and simple.

## 4. Errors and Issues

**Missing labels (required fix).**

- **What is wrong:** each `print()` shows only the value. For example, your second line of output is `4`, but it should be `Number of items: 4`.
- **Why it matters:** the exercise asks for the order *and format* shown in the examples.
- **How to fix it:** `print()` accepts more than one thing, separated by commas. It puts one space between them.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `groceries` with the four strings | Pass | Correct values and order |
| 2. Print the whole list | Pass | `print(groceries)` |
| 3. Print the number of items | Pass | Uses `len()` |
| 4. Print the first item | Pass | Uses index 0 |
| 5. Print the second item | Pass | Uses index 1 |
| 6. Print the last item | Pass | Uses index -1 |
| 7. Get values from `groceries` itself | Pass | Nothing is typed in by hand |
| 8. Works with a different list | Pass | No value depends on this list's contents or length |
| Output: five lines in the shown order and format | Needs work | Order is right, labels are missing |
| Input and constraints | Pass | No `input()`, loops, slicing or list methods |

## 6. Suggested Correction

Here is the fix for the first line only.

Find:

```python
print(groceries)
```

Replace with:

```python
print("Grocery list:", groceries)
```

Apply the same idea to the other four lines yourself. Copy each label exactly from Example 1, including capital letters and colons.

## 7. Concepts to Review

- **Printing several values:** how commas work inside `print()`.

Your list indexing and `len()` need no review.

## 8. Final Recommendation

**Revise and resubmit.** Add the five labels, run the program, and send your code with its output.
