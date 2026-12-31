# For Loops: Medium Exercise 07 (17 of 35): Secret Message

## Objective

Practice building a new string inside a `for` loop, changing or skipping characters along the way.

## Problem

A running club wants to disguise its meeting messages. Write a **complete program** that turns a message into a coded version.

## Tools You Will Need

- **Building a string:** start with an empty string, `result = ""`, and add to it with `result += text`.
- **Membership test:** `ch in "abc"` is `True` when the character `ch` is `a`, `b` or `c`.

## Requirements

1. Ask for the message using the prompt `Enter message: `.
2. Use a `for` loop that goes directly over the message.
3. Build the coded message with these rules:
   - A space is **left out**.
   - A vowel (`a`, `e`, `i`, `o`, `u`, in uppercase or lowercase) becomes `*`.
   - Every other character stays exactly as it is.
4. Count how many spaces were left out.
5. After the loop, print `Coded: M`, where `M` is the coded message, then `Spaces removed: N`.

## Input and Output

**Input:** One message with at least one character. No error checking is needed.

**Output:** Two result lines.

## Examples

Example 1:

```text
Enter message: Run fast today
Coded: R*nf*stt*d*y
Spaces removed: 2
```

Example 2:

```text
Enter message: At 5 AM!
Coded: *t5*M!
Spaces removed: 2
```

## Constraints

- Do not use `.replace()`, `.count()`, `.join()`, a `while` loop, lists, or functions of your own.
- Use one `for` loop.

## Optional Hint

Each character has three possible fates. Check that uppercase vowels are handled too.

## What to Submit

Send your code, either pasted in the chat or as `for_loops_medium_07.py`, with the output for both examples.
