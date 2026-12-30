# Lists 1: Today's Menu Cleanup

**Difficulty:** Level 1 (Foundation)

**Topics Covered:** Lists, loops, string methods, membership checks

## Problem Description

The canteen's menu was typed in a hurry. It has extra spaces, mixed capitals, blank entries and repeats. Clean it up.

## Requirements

Write a function `clean_menu(items)` that returns a **new list** with:

1. Surrounding spaces removed and all names in lowercase.
2. Blank entries skipped.
3. No duplicates, keeping the order of first appearance.

## Input

A list of strings.

## Output

A list of strings.

## Constraints

- Use only lists (no dictionaries or sets).
- The input list may be empty.
- Don't change the original list.

## Sample Execution

```python
menu = ["  Lumpia", "pancit ", "LUMPIA", "", "   ", "Turon", "pancit"]
print(clean_menu(menu))   # ['lumpia', 'pancit', 'turon']
print(clean_menu([]))     # []
```

## Expected Skills

Building a new list step by step and deciding *when* to add to it.

## Before You Code

In your own words: **for one item in the menu, what has to happen, and in what order?** Write a few short lines, then turn each line into code.

1. Remove white space and turn them into lower case
2. Check if the item is empty
3. Check if the item is already in the clean list
