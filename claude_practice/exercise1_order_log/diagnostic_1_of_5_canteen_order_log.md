# Diagnostic 1 of 5: Canteen Order Log

**Difficulty:** Level 2 (Application)  
**Topics Covered:** Strings, lists, dictionaries, loops, conditionals, input validation

---

## Problem Description

A school canteen takes pre-orders through a group chat. Each order is typed by hand as `customer, item, quantity`, so spacing and capitalization are inconsistent and some entries are wrong. You need to turn the raw messages into a clean summary.

---

## Requirements

Write a function `summarize_orders(lines)` that returns a dictionary with these four keys:

1. `"items"`: each item mapped to its total quantity.
2. `"customers"`: each customer mapped to a list of the unique items they ordered, in the order first ordered.
3. `"invalid"`: a list of the rejected lines, exactly as originally written.
4. `"top_item"`: the item with the highest total quantity. Break ties alphabetically. Use `None` if there are no valid orders.

* **Input:** A list of strings. You may hard-code it in your program, so `input()` isn't needed.
* **Output:** The returned dictionary. Item names are lowercase, and customer names are capitalized (`"Ana"`).

---

## Constraints

- A line is valid only if it has exactly three comma-separated fields, none of them empty.
- Quantity must be a positive whole number.
- Surrounding spaces and letter case must not create duplicate customers or items.
- The list may be empty.
- Don't import any libraries.

---

## Sample Execution

### Input

```python
lines = [
    "ana, Lumpia, 3",
    "  BEN ,pancit,1",
    "Ana, pancit , 2",
    "carl, lumpia, two",
    "ben, Lumpia, 2",
    "dina, , 4",
    "ANA, lumpia, 1",
]
```

### Returned Value (formatted for readability)

```python
{
    "items": {"lumpia": 6, "pancit": 3},
    "customers": {
        "Ana": ["lumpia", "pancit"],
        "Ben": ["pancit", "lumpia"],
    },
    "invalid": ["carl, lumpia, two", "dina, , 4"],
    "top_item": "lumpia",
}
```

---

## Expected Skills

Cleaning text, choosing how to build nested data, validating before updating, and handling ties and empty input.