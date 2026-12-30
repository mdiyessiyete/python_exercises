# Exercise Feedback: For Loops Beginner 05, Cheer Speller

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your `Ana` output matches the example exactly.

## Your Submission

```python
name = input("Enter a name: ")

for letter in name:
    print(f"Give me a {letter}!")
print(f"Go, {name}!")
```

## 2. What You Did Correctly

- `for letter in name:` takes one character from the string on each pass, with no `range()` or index numbers. A string is an *iterable*: something a `for` loop can go through item by item.
- `letter` is a clear name for what each item is.
- The final `print()` is outside the loop, so the full name is cheered once.
- Capitals and punctuation match the required format, which was the problem in Exercise 04.

## 3. What Could Be Improved

No changes are needed.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Prompt `Enter a name: ` | Pass | Matches exactly |
| Loop directly over the string | Pass | `for letter in name` |
| `Give me a X!` for each letter, as typed | Pass | Capitalization is unchanged |
| `Go, NAME!` once, after the loop | Pass | Not indented |
| Only two `print()` calls | Pass | One inside, one after |
| No `while`, lists or your own functions | Pass | None used |

You did not send the `Jo` output. From reading the code, it will produce the expected lines.

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

None required.

**Optional check for yourself** (predict before running): if someone typed `Jo Ann`, what would the loop print for the space?

The space is included. A for ch in name: loop visits every character, so Jo Ann gives six iterations: J, o, space, A, n, n. With a plain print(ch), the space shows up as what looks like a blank line.

What it prints for the space depends on the loop body. print(ord(ch)) would show 32, and print(repr(ch)) would show ' '. If your loop filters characters (with isalpha(), for example), the space would be skipped.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Beginner Exercise 06.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner |
| Completed | 4 of 35 (Exercises 01, 02, 03 and 05) |
| Needs revision | Exercise 04 |
| Demonstrated well | `range()`, looping over a string, running totals, exact output format, indentation |
| Practice again | Avoiding unnecessary counters |
