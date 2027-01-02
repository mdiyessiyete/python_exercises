# Python Lists: Beginner Exercise 09 of 35

## Objective

Practice **inserting** an item at a chosen position, **finding** where an item is, and **counting** how often a value appears.

## Problem

You are updating your to-do list for the day. Write a **complete program** that adds two tasks in particular places and reports on the result.

## Requirements

1. Create a list variable named `tasks` containing these strings, in this order: `"laundry"`, `"study"`, `"cook"`, `"study"`.
2. Insert `"exercise"` at the **beginning** of the list.
3. Insert `"rest"` **immediately before** `"cook"`. Your program must find the position of `"cook"` using the list. Do not type its index as a number.
4. Print the updated list.
5. Print the index where `"cook"` is **now**.
6. Print how many times `"study"` appears.
7. Your program must still work, without changing any line other than the one that creates the list, for a different list. Assume it contains `"cook"` **exactly once**. It might not contain `"study"` at all.

## Input and output

- **Input:** none. Do not use `input()`.
- **Output:** three lines, in the format below.

## Examples

**Example 1** (the list you must submit)

```text
Tasks: ['exercise', 'laundry', 'study', 'rest', 'cook', 'study']
Cook is at index: 4
Study sessions: 2
```

**Example 2** (for testing only: `tasks = ["cook", "clean"]`)

```text
Tasks: ['exercise', 'rest', 'cook', 'clean']
Cook is at index: 2
Study sessions: 0
```

## Constraints

- You may use `print()` and list methods.
- Do not use loops, your own functions, or slicing.
- Do not create a second list or reassign `tasks` to a new list.

## Optional hint

Think about what happens to the position of `"cook"` each time you insert something in front of it.

## What to submit

Send your code and the output you got when you ran it.
