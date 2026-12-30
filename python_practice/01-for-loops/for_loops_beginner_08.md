# For Loops: Beginner Exercise 08 of 35: Letter Counter

## Objective

Practice checking each item in a `for` loop with an `if` statement, and counting the matches.

## Problem

Write a **complete program** that asks for a word and a letter, then counts how many times that letter appears in the word.

## Requirements

1. Ask for the word using the prompt `Enter a word: `.
2. Then ask for the letter using the prompt `Enter a letter: `.
3. Use a `for` loop that goes directly over the word, without `range()` or index numbers.
4. Inside the loop, use an `if` statement to check whether the current character matches the letter.
5. Keep a count of the matches.
6. After the loop, print `The letter X appears C time(s) in WORD.` exactly once, where `X` is the letter, `C` is the count and `WORD` is the word.

## Input and Output

**Input:** A word with at least one letter, then exactly one letter. You may assume both are lowercase and valid, so no error checking is needed.

**Output:** The two prompts and one result line. A letter that is not in the word gives a count of 0.

## Examples

Example 1:

```text
Enter a word: banana
Enter a letter: a
The letter a appears 3 time(s) in banana.
```

Example 2:

```text
Enter a word: runner
Enter a letter: z
The letter z appears 0 time(s) in runner.
```

The text `time(s)` is printed exactly as shown, whatever the count is.

## Constraints

- Do not use the string method `.count()`.
- Do not use a `while` loop, lists, or functions of your own.

## Optional Hint

You used a counter in Exercise 02. This time, think about whether it should go up on every pass or only on some of them.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_beginner_08.py`, with the output for both examples.
