# Lists 3: Orders by Customer

**Difficulty:** Level 2 (Application)

**Topics Covered:** Nested lists, indexing, loops, searching a list, updating values in place

## Problem Description

The canteen's orders are already clean, but each one is a separate entry. The staff need them grouped, so each customer appears once with everything they ordered.

## Requirements

Write a function `group_orders(orders)` that returns a list with one entry per customer, in this shape:

```python
[customer, total_quantity, [items]]
```

1. Customers appear in the order of their first order.
2. `total_quantity` is the sum of all their quantities.
3. `items` has no duplicates and keeps first-ordered order.

## Input

A list of orders, each shaped `[customer, item, quantity]`.

## Output

A list of `[customer, total_quantity, items]` entries.

## Constraints

- Use only lists (no dictionaries or sets).
- Input is already clean and valid, so no `strip()` or `lower()` is needed.
- The list may be empty.
- Don't change the original list.

## Sample Execution

```python
orders = [
    ["Ana", "lumpia", 3],
    ["Ben", "pancit", 1],
    ["Ana", "pancit", 2],
    ["Ben", "pancit", 2],
    ["Ana", "lumpia", 1],
]

print(group_orders(orders))
# [['Ana', 6, ['lumpia', 'pancit']], ['Ben', 3, ['pancit']]]

print(group_orders([]))
# []
```

## Expected Skills

Working with a list inside a list, finding an existing entry, and deciding whether to create or update.

## Warm-Up: Predict First

```python
data = [["Ana", 6, ["lumpia", "pancit"]]]
print(data[0])
print(data[0][1])
print(data[0][2][1])
```

## Before You Code

In your own words: **for one order, how will you know whether the customer is already in your result? What do you do in each case?**

## Test Cases of Your Own

Add two that you think could break your code.

1.
2.
