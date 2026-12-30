# Exercise Feedback: For Loops Beginner 08, Letter Counter

## 1. Overall Assessment

**Correct. Completed.** Your code meets every requirement, and your output matches Example 1.

## Your Submission

```python
word = input("Enter a word: ")
letter = input("Enter a letter: ")

count = 0
for character in word:
    if character == letter:
        count += 1

print(f"The letter {letter} appears {count} time(s) in {word}.")
```

## 2. What You Did Correctly

- `for character in word:` goes through the word one character at a time.
- `if character == letter:` compares each character with the letter. `==` asks "are these equal?", while `=` stores a value.
- `count += 1` is indented under the `if`, so it runs only on a match.
- `count = 0` is before the loop, so a letter that never appears correctly gives 0.
- The `print()` is outside the loop, so the result appears once.

## 3. What Could Be Improved

No changes are needed. Your names `word`, `letter`, `character` and `count` make the code easy to read.

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Word prompt | Pass | Matches exactly |
| Letter prompt, asked second | Pass | Matches exactly |
| Loop directly over the word | Pass | `for character in word` |
| `if` statement to check each character | Pass | `if character == letter` |
| Keep a count of matches | Pass | `count += 1` |
| Result line once, after the loop | Pass | Format matches |
| No `.count()`, `while`, lists or your own functions | Pass | Your variable named `count` is not the `.count()` method |

You did not send the output for Example 2. From reading the code, it will give a count of 0.

## 6. Suggested Improvements or Corrected Example

No correction is needed.

## 7. Concepts to Review

None required.

**Optional check for yourself** (predict before running): what count would you get for the word `banana` if you typed `A` as the letter?

It's **0** if the comparison is case-sensitive, because `'A'` and `'a'` are different characters in Python:

```python
print("banana".count("A"))  # 0
```

If your code lowercases the input first (such as `letter.lower()`), you'd get **3**. A loop using `if ch == letter:` without any lowercasing gives 0.

## 8. Final Recommendation

**Ready for the next exercise.** Say "next" for Beginner Exercise 09.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Beginner |
| Completed | 7 of 35 (Exercises 01, 02, 03, 05, 06, 07 and 08) |
| Needs revision | Exercise 04 |
| Demonstrated well | `range()`, looping over a string, running totals, counting with an `if` inside a loop |
| Practice again | Nothing new from this exercise |
