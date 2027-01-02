# Python Lists: Beginner Exercise 07 of 35

## Objective

Practice **slicing**: taking a part of a list as a new, smaller list.

## A short introduction

A slice is written as `items[start:stop]`. It begins at index `start` and stops **before** index `stop`. For example, with `letters = ["a", "b", "c", "d"]`, the slice `letters[1:3]` gives `['b', 'c']`.

You can also leave out `start` or `stop`, and you can use negative indexes. Working out what those do is part of this exercise.

## Problem

Write a **complete program** that shows different parts of a list of weekdays.

## Requirements

1. Create a list variable named `days` containing `"Mon"`, `"Tue"`, `"Wed"`, `"Thu"`, `"Fri"`, `"Sat"`, `"Sun"`, in this order.
2. Print the **first three** items.
3. Print the **last two** items.
4. Print everything **except the first and last** items.
5. Print the whole list afterwards, to show that slicing did not change it.
6. Get requirements 2 to 4 with slices of `days`.
7. Your program must still work, without changing any line other than the one that creates the list, for a different list. Assume it has **at least 3 items**.

## Input and output

- **Input:** none. Do not use `input()`.
- **Output:** four lines, in the format below.

## Examples

**Example 1** (the list you must submit)

```text
First three: ['Mon', 'Tue', 'Wed']
Last two: ['Sat', 'Sun']
Middle part: ['Tue', 'Wed', 'Thu', 'Fri', 'Sat']
Full list: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
```

**Example 2** (for testing only: `days = ["A", "B", "C"]`)

```text
First three: ['A', 'B', 'C']
Last two: ['B', 'C']
Middle part: ['B']
Full list: ['A', 'B', 'C']
```

## Constraints

- You may use `print()` and slicing.
- Do not use loops, functions, or list methods.

## Optional hint

For requirement 7, think about which kind of index counts from the end of a list.

## What to submit

Send your code and the output you got when you ran it. Testing with Example 2 is a good way to check requirement 7.
