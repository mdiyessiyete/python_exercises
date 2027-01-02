# Python Lists: Beginner Exercise 02 of 35

## Objective

Practice **changing** items in a list by using their index. Lists are **mutable**, which means you can change their contents after creating them.

## Problem

You have a list of chairs' colors that need repainting. Write a **complete program** that shows the list, changes two of the colors, and shows the list again.

## Requirements

1. Create a list variable named `colors` containing these strings, in this order: `"red"`, `"green"`, `"blue"`, `"yellow"`.
2. Print the list before making any changes.
3. Replace the first item with `"pink"`.
4. Replace the last item with `"black"`.
5. Print the changed list.
6. Print the number of items in the changed list.
7. Change the existing `colors` list. Do not create a second list or reassign `colors` to a whole new list.
8. Your program must still work, without changing any line other than the one that creates the list, if the list holds different items. Assume it always has **at least 2 items**.

## Input and output

- **Input:** none. Do not use `input()`.
- **Output:** three lines, in the order and format shown below.

## Examples

**Example 1** (the list you must submit)

```text
Before: ['red', 'green', 'blue', 'yellow']
After: ['pink', 'green', 'blue', 'black']
Number of items: 4
```

**Example 2** (for testing only: `colors = ["white", "gray"]`)

```text
Before: ['white', 'gray']
After: ['pink', 'black']
Number of items: 2
```

## Constraints

- You may use `print()` and `len()`.
- Do not use loops, functions, slicing, or list methods.

## Optional hint

An index can appear on the **left** side of `=` as well as inside `print()`.

## What to submit

Send your code and the output you got when you ran it.
