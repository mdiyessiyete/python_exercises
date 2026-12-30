# Lists 2: Canteen Sales Tracker — Feedback

## Score: 86/100

| Criterion | Score |
|---|---:|
| Correctness and functionality | 26/30 |
| Logic and problem-solving | 22/25 |
| Readability and organization | 13/15 |
| Use of Python concepts | 14/15 |
| Edge cases and error handling | 6/10 |
| Efficiency | 5/5 |

**Correctness:** All three sample cases are right, but one valid input gives a wrong answer.

## What You Did Well

- `enumerate(sales, start=1)` gives day numbers directly, with no manual counter or `+ 1`.
- Using `>` rather than `>=` keeps the **earliest** day on a tie.
- You handled the empty list before dividing, which avoids a `ZeroDivisionError`.
- You followed the constraints and didn't change the input list.

## The Bug to Fix

Predict the result, then run it:

```python
print(analyze_sales([0, 0, 0]))   # a week where the canteen was closed
```

**Rationale:** Sales can be zero. Trace `sale > max_value` for each day and watch what happens to `best_day`.

Look here:

```python
    max_value = 0
    best_day = 0
```

**Hint:** These starting values claim something about a day you haven't looked at yet. What could they be so that day 1 is always recorded, even if its sales are 0?

Try the fix yourself. All three samples should still pass.

## Small Cleanups

### 1. Spacing around `=`

**Rationale:** Consistent spacing is easier to read.

Find:

```python
            max_value= sale
```

Replace:

```python
            max_value = sale
```

### 2. A more idiomatic empty check

**Rationale:** An empty list counts as `False`, so `not sales` is the usual way to write this.

Find:

```python
    if sales == []:
```

Replace:

```python
    if not sales:
```

## Efficiency

Two passes over the list is **O(n)** time. The second pass is needed because you can't know the average until the total is finished. `slow_days` can use up to **O(n)** extra space.

## Still to Send

- Your fix for the bug.
- Two test cases of your own.
- A short answer: why can't the slow days be found in the first loop?
