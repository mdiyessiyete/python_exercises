# Python Lists: Beginner Exercise 03 of 35

## Objective

Practice starting with an **empty list** and **adding** items to it one at a time.

## Problem

Write a **complete program** that asks the user for three movie titles, collects them in a list, and shows the result.

## Requirements

1. Create an empty list variable named `movies`.
2. Ask the user for three movie titles, one at a time, using exactly these prompts: `Movie 1: `, `Movie 2: `, `Movie 3: ` (each ends with a colon and a space).
3. Add each title to the end of `movies` using a list method.
4. Print the whole list.
5. Print the number of movies, using the list to get the count.
6. Print the movie that was entered last, taken from the list.

## Input and output

- **Input:** three movie titles. Any text is accepted exactly as typed. You do not need to check for empty or repeated titles.
- **Output:** three lines after the prompts, in the format below.

## Examples

**Example 1**

```text
Movie 1: Up
Movie 2: Coco
Movie 3: Soul
Movies: ['Up', 'Coco', 'Soul']
Total movies: 3
Last added: Soul
```

**Example 2**

```text
Movie 1: Heneral Luna
Movie 2: Up
Movie 3: Up
Movies: ['Heneral Luna', 'Up', 'Up']
Total movies: 3
Last added: Up
```

## Constraints

- You may use `input()`, `print()`, `len()` and one list method for adding to the end.
- Do not type the titles into the list when you create it.
- Do not use loops, functions or slicing. Writing similar lines three times is fine here.

## Optional hint

The list method you need has a name that means "attach to the end". It is written after the list's name with a dot.

## What to submit

Send your code and the output from one run.
