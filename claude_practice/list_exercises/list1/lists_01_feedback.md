# Lists 1: Today's Menu Cleanup — Feedback

## Score: 92/100

| Criterion | Score |
|---|---:|
| Correctness and functionality | 30/30 |
| Logic and problem-solving | 24/25 |
| Readability and organization | 10/15 |
| Use of Python concepts | 13/15 |
| Edge cases and error handling | 10/10 |
| Efficiency | 5/5 |

**Your solution is correct.** It returns `['lumpia', 'pancit', 'turon']` and `[]`, and leaves the original list unchanged.

## What You Did Well

- You **clean before you check**, so `"   "` becomes `""` and is skipped, and `"LUMPIA"` matches `"lumpia"`.
- You planned in plain words first, then coded each step.
- You wrapped it in a function that *returns* a value, with a proper `main()`.

## Recommended Improvements

### 1. Don't name a variable `list`

**Rationale:** It hides Python's built-in `list`, so calling `list(...)` inside this function would fail. The spec also asked for `items`.

Find:

```python
def clean_menu(list):
    # RECEIVE list
```

Replace:

```python
def clean_menu(items):
    """Return unique, non-blank, lowercase names in first-seen order."""
```

Find:

```python
    for item in list:
```

Replace:

```python
    for item in items:
```

### 2. Flatten the conditions

**Rationale:** You have two levels of `if`/`else` and two `continue`s, but only one case does any work: the item isn't blank **and** isn't already there. Stating that directly is easier to read.

Find:

```python
    # SKIP blank entries
        if item == "":
            continue
    # DO NOT KEEP DUPLICATES, keep order of first appearance
        else:
            if item in clean_list:
                continue
            else:
                clean_list.append(item)
```

Replace:

```python
        # keep only new, non-blank names
        if item and item not in clean_list:
            clean_list.append(item)
```

An empty string counts as `False`, so `if item` means "if it isn't blank".

### 3. Remove the leftover `...`

**Rationale:** It was a placeholder, and it sits after `return`, so it never runs.

Find:

```python
    return clean_list
    ...
```

Replace:

```python
    return clean_list
```

## Efficiency

`item not in clean_list` searches the list one element at a time, so the worst case is **O(n²)** for n items. That's fine for a menu, and it's the right choice under the lists-only rule.

## Check Your Understanding

What should `clean_menu` return for these? Predict first, then run them.

```python
["", "  ", "\t"]
["Iced Tea", "iced  tea"]   # two spaces in the second
```

**My predictions:**

1. []
2. ["iced tea"]

**Wrong!**

The first is right: "\t".strip() gives "", because strip() removes tabs and newlines as well as spaces. So all three entries are skipped.

The second isn't quite right. clean_menu returns:

```python
['iced tea', 'iced  tea']
```

`strip()` only trims the ends of a string. The two spaces between the words stay, so Python sees two different strings and your duplicate check keeps both.

Optional challenge: make both count as "iced tea". Here's a first hint. Run this and study the result:

```python
print("  iced    tea  ".split())
```

Notice that the parentheses are empty, unlike your earlier split(",").

That gives you a list of words. Your job is to turn that list back into one string with single spaces. Try it, or ask for the next hint. This goes beyond the original requirements, so your score doesn't change.

## Difference
```python
# Buggy
clean_list = []
    for item in menu:
        item = item.strip().lower().split()
        if item and item not in clean_list:
            clean_list.append(item)
            for item in clean_list:
                if len(item) > 1:
                    item = " ".join(item)
                    clean_list.append(item)
```

and 

```python
# Correct
clean_list = []
    for item in menu:
        item = item.strip().lower().split()
        item = " ".join(item)
        if item and item not in clean_list:
            clean_list.append(item)
```

Why:

1. `split()` turns item into a list: ['iced', 'tea']. That list is what gets appended.
2. The inner loop appends to clean_list while looping over it, so there's always another element to visit.
3. The next element is the string "iced tea". len() of a string counts characters, so it passes > 1, and " ".join() spaces out every letter. That longer string is appended too, and so on forever.

With one-word items you get a different bug: they stay as lists, such as ['lumpia'].

The fix is about timing. Each item should be a finished, clean string before you check for duplicates. Then you don't need the inner loop.

Find:

```python
            for item in clean_list:
                if len(item) > 1:
                    item = " ".join(item)
                    clean_list.append(item)
```                    

Replace it with nothing (delete it).

Then add one line of your own between these two:

```python
        item = item.strip().lower().split()
        if item and item not in clean_list:
```

Here's how join works with different data:

```python
words = ["halo", "halo"]
print("-".join(words))   # halo-halo
```

What goes before .join, and what goes inside it, for your case? After adding your line, test with:

```python
["Iced Tea", "iced    tea", "  ", "Lumpia"]
```

You should get ['iced tea', 'lumpia'].