# For Loops: Beginner Exercise 05 of 35: Cheer Speller

## Objective

Practice using a `for` loop to go through the characters of a string directly, one at a time.

## Problem

Supporters at a race want to spell out a runner's name. Write a **complete program** that asks for a name, cheers each letter on its own line, and then cheers the whole name.

## Requirements

1. Ask for the name using the prompt `Enter a name: `.
2. Use a `for` loop that goes **directly over the string**. Do not use `range()` or index numbers such as `name[0]`.
3. For each letter, print `Give me a X!`, where `X` is the current letter, exactly as typed.
4. After the loop, print `Go, NAME!` exactly once, where `NAME` is the name exactly as typed.

## Input and Output

**Input:** One name. You may assume it has at least one letter and only letters (no spaces or symbols), so no error checking is needed.

**Output:** One line per letter, followed by the final cheer.

## Examples

Example 1:

```text
Enter a name: Ana
Give me a A!
Give me a n!
Give me a a!
Go, Ana!
```

Example 2:

```text
Enter a name: Jo
Give me a J!
Give me a o!
Go, Jo!
```

You do not need to change `a` to `an` or change any letter's capitalization.

## Constraints

- Use only two `print()` calls.
- Do not use a `while` loop, lists, or functions of your own.

## Optional Hint

A `for` loop can take items from more than just `range()`. Ask yourself what the "items" inside a string are.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_beginner_05.py`, with the output for two tests: `Ana` and `Jo`.
