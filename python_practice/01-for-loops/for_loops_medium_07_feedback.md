# Exercise Feedback: For Loops Medium 07 (17 of 35), Secret Message

## 1. Overall Assessment

**Partially correct. Needs revision.** The program behaves correctly, but it uses a list, which the constraints did not allow.

## Your Submission

```python
message = input("Enter message: ")

result = ""
space_qty = 0
for character in message:
    if character == " ":
        space_qty += 1
        continue
    elif character.lower() in ["a", "e", "i", "o", "u"]:
        result += "*"
    else:
        result += character
print(f"Coded: {result}")
print(f"Spaces removed: {space_qty}")
```

## 2. What You Did Correctly

- `character.lower()` handles uppercase and lowercase vowels with one check, while the `else` branch still adds the original character.
- Spaces are counted and never added to `result`.
- `result` and `space_qty` start before the loop.
- One loop goes directly over the message.

## 3. What Could Be Improved (optional)

`continue` means "skip the rest of this pass and go to the next one". Here there is nothing left to skip, because `elif` and `else` do not run once the `if` branch has run.

**Find:**

```python
        space_qty += 1
        continue
```

**Replace** with:

```python
        space_qty += 1
```

## 4. Errors and Issues

**A list was used.** `["a", "e", "i", "o", "u"]`, with square brackets, is a list. You can test membership in a plain string instead, as shown under "Tools You Will Need". It behaves the same here, because `character` is always a single character.

**Find:**

```python
    elif character.lower() in ["a", "e", "i", "o", "u"]:
```

**Replace** with:

```python
    elif character.lower() in "aeiou":
```

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Prompt `Enter message: ` | Pass | Matches exactly |
| Loop directly over the message | Pass | `for character in message` |
| Spaces left out, vowels become `*`, others kept | Pass | All three cases work |
| Count the removed spaces | Pass | `space_qty` |
| Two result lines after the loop | Pass | Format matches |
| One `for` loop | Pass | One loop |
| No `.replace()`, `.count()`, `.join()`, `while`, lists or your own functions | Needs work | A list is used for the vowels |

**Test output:** you sent Example 1. Example 2 was not included.

## 6. Suggested Improvements or Corrected Example

The required fix is the one line in section 4.

## 7. Concepts to Review

- **Strings and lists:** quotes make a string (`"aeiou"`), square brackets make a list. Both work with `in`.
- **Constraints:** read them again after your code works, as a final check.

## 8. Final Recommendation

**Revise and resubmit.** Change the vowel check, run both examples, and send the code with both outputs.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium |
| Completed | 13 of 35 (Exercises 01, 02, 03, 05 to 13 and 16) |
| Needs revision | Exercises 04, 14, 15 and 17 |
| Demonstrated well | Building a string in a loop, handling upper and lowercase |
| Practice again | Checking constraints and exact text before submitting |
