# Lists 2: Canteen Sales Tracker — Final Feedback

## Score: 95/100 (up from 86)

| Criterion | Score |
|---|---:|
| Correctness and functionality | 30/30 |
| Logic and problem-solving | 23/25 |
| Readability and organization | 13/15 |
| Use of Python concepts | 14/15 |
| Edge cases and error handling | 10/10 |
| Efficiency | 5/5 |

**Your fix works.** All four calls give correct results, and `[0, 0, 0]` now returns `(0, 1, [])`. Because sales can't be negative, a total of 0 means every day was 0.

## What Could Be Better

**Rationale:** `if total == 0:` patches the symptom. The cause is that `max_value = 0` and `best_day = 0` describe a day that doesn't exist. If you start with day 1's real value, no special case is needed.

## Solution

Find:

```python
    total = 0
    max_value = 0
    best_day = 0

    if not sales:
        return 0, None, []
```

Replace:

```python
    if not sales:
        return 0, None, []

    total = 0
    max_value = sales[0]
    best_day = 1
```

Find:

```python
    if total == 0:
        return 0, 1, []

```

Replace it with nothing (delete it).

The empty check must come first, because `sales[0]` raises an `IndexError` on an empty list.

### Full function for reference

```python
def analyze_sales(sales):
    if not sales:
        return 0, None, []

    total = 0
    max_value = sales[0]
    best_day = 1

    for day, sale in enumerate(sales, start = 1):
        total += sale
        if sale > max_value:
            max_value = sale
            best_day = day

    ave_sale = total / len(sales)
    slow_days = []

    for day, sale in enumerate(sales, start = 1):
        if sale < ave_sale:
            slow_days.append(day)

    return total, best_day, slow_days
```

## Why can't the slow days be found in the first loop?

A slow day is one **below the average**, and the average needs the total of **all** days. During the first loop, the total is still incomplete.

For example, with `[100, 900]`, the average so far on day 1 is 100, so day 1 doesn't look slow. The real average is 500, so it is. The first loop finishes the total, and the second compares each day with the correct average.

## Test Cases to Add

| Input | Expected | What it checks |
|---|---|---|
| `[200]` | `(200, 1, [])` | A single day |
| `[0, 500, 0]` | `(500, 2, [1, 3])` | Zeros around the best day |

## Takeaway

When looking for the largest value, start with the **first real item** instead of a guessed number.
