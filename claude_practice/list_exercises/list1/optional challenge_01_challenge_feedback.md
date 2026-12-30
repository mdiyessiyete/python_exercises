# Lists 1: Double-Space Challenge — Feedback

**It works.** The output is:

```python
['lumpia', 'pancit', 'turon', 'iced tea']
```

You solved the challenge: each item is now a finished, clean string **before** the duplicate check, and the nested loop is gone.

## Optional Cleanups

### 1. `strip()` is now unnecessary

**Rationale:** `split()` with empty parentheses already ignores leading and trailing whitespace.

### 2. `item` changes type along the way

**Rationale:** It goes from string to list to string. A separate name such as `words` shows what each value holds.

Find:

```python
    # REMOVE whitespace and in lower case, and split
        item = item.strip().lower().split()
    # JOIN the splitted items
        item = " ".join(item)
```

Replace:

```python
        # lowercase, then collapse all extra whitespace
        words = item.lower().split()
        item = " ".join(words)
```

You can also delete `# RECEIVE list`. Good comments explain *why*, not what the next line plainly does.

## What You Practiced

- Building a list with `append`.
- Checking membership with `not in`.
- Moving between a string and a list with `split` and `join`, which you'll need for the canteen problem.

## Next

**Lists 2**, which works with positions and numbers.
