# Python Lists: Beginner Exercise 04 of 35

## Objective

Practice **removing** items from a list in two ways: by **value** and by **position**.

## Problem

People are waiting in a queue. Ben decides to leave, and then the person at the end of the queue leaves too. Write a **complete program** that updates the list and reports what happened.

## Requirements

1. Create a list variable named `queue` containing these strings, in this order: `"Ana"`, `"Ben"`, `"Carlo"`, `"Dina"`.
2. Print the starting queue.
3. Remove `"Ben"` by using his **name**, not his index.
4. Remove the **last** item using a different list method, one that also gives you back the item it removed. Store that item in a variable.
5. Print the removed person's name using that variable.
6. Print the remaining queue.
7. Print how many people are left.
8. Your program must still work, without changing any line other than the one that creates the list, for a different queue. Assume it has **at least 2 names** and contains `"Ben"` exactly once.

## Input and output

- **Input:** none. Do not use `input()`.
- **Output:** four lines, in the format below.

## Examples

**Example 1** (the list you must submit)

```text
Starting queue: ['Ana', 'Ben', 'Carlo', 'Dina']
Left from the end: Dina
Remaining queue: ['Ana', 'Carlo']
People left: 2
```

**Example 2** (for testing only: `queue = ["Ben", "Liza", "Marco"]`)

```text
Starting queue: ['Ben', 'Liza', 'Marco']
Left from the end: Marco
Remaining queue: ['Liza']
People left: 1
```

## Constraints

- You may use `print()`, `len()` and list methods for removing items.
- Do not use loops, functions, slicing, or `del`.
- Do not create a second list or reassign `queue` to a new list.

## Optional hint

One method asks *"which value should I remove?"* The other removes from the end if you give it nothing, and hands the item back to you.

## What to submit

Send your code and the output you got when you ran it.
