# Exercise Feedback: Python Lists, Medium 03

## 1. Overall Assessment

**Partially correct. Needs revision.** Example 1 prints correctly, but other data can give wrong results.

## 2. What You Did Correctly

- One position number is used to read both `prices` and `quantities`, which is the idea behind parallel lists.
- `line_totals` is built with `append()` in the right order.
- `sum(line_totals)` gives the grand total.

## 3. What Could Be Improved

Comments such as `# given` are fine. The fixes below matter more.

## 4. Errors and Issues

### Issue 1: the biggest expense is not searched for

- **Code:** `print(f"Biggest expense: {items[0]} ({line_totals[0]})")`
- **What is wrong:** it always reports the **first** item.
- **Why you didn't notice:** in Example 1 and Example 2, the first item happens to be the answer.
- **Test that shows it:** `items = ["pen", "bag"]`, `prices = [12, 300]`, `quantities = [1, 1]`. The answer should be `bag (300)`, but your code says `pen (12)`.
- **How to fix it:** first find the largest value in `line_totals`, then find its position. You have used tools for both.

### Issue 2: `items.index(item)` goes wrong with repeated names

- **Code:** `item_index = items.index(item)`
- **What is wrong:** `index()` always returns the **first** match. With two items named `"pen"`, both would use the first pen's price and quantity.
- **Why it counts:** requirement 6 asks the program to work with different data, and nothing says names are unique.
- **How to fix it:** loop over the **positions** instead of the names.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create the three lists | Pass | Correct data |
| 2. Build `line_totals` | Needs work | Wrong for repeated names |
| 3. Print each name and total | Needs work | Same `index()` problem |
| 4. Print `line_totals` and grand total | Pass | Correct |
| 5. Report the biggest line, first if tied | Needs work | Always reports the first item |
| 6. Works with different data | Needs work | Because of both issues |
| Output format | Pass | Matches Example 1 |
| Input and constraints | Pass | No disallowed features |

## 6. Suggested Correction

**Issue 2.** `range(len(items))` gives the positions 0, 1, 2 and so on.

Find:

```python
for item in items:
    item_index = items.index(item)
    total = prices[item_index] * quantities[item_index]
    line_totals.append(total)
```

Replace with:

```python
for i in range(len(items)):
    total = prices[i] * quantities[i]
    line_totals.append(total)
```

Then change your **second** loop in the same way.

**Issue 1.** Fill in the two blanks yourself.

Find:

```python
print(f"Biggest expense: {items[0]} ({line_totals[0]})")
```

Replace with:

```python
biggest_total = ___
biggest_index = ___
print(f"Biggest expense: {items[biggest_index]} ({biggest_total})")
```

## 7. Concepts to Review

- **`range(len(...))`:** for looping over positions when you need to read several lists.
- **`max()` and `index()`:** one finds a value, the other finds where it is.

## 8. Final Recommendation

**Revise and resubmit.** Send your code with the output from Example 1 and from the `pen` / `bag` test above.
