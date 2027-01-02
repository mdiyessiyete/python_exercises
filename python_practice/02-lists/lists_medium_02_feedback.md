# Exercise Feedback: Python Lists, Medium 02

## 1. Overall Assessment

**Correct. Completed.**

Your output matches Example 1. I also ran your logic with the lists from Examples 2 and 3, and both matched.

## 2. What You Did Correctly

- `if name not in attendees:` adds each person only the first time, so first-appearance order is kept.
- `sign_ins.count(name)` is counted on the **original** list, which is the one that holds the repeats.
- `name_count > 1 and name not in repeaters` checks both conditions, so each repeater is listed once.
- Building both lists in one loop over `sign_ins` is neat, and keeps both in the right order.
- An empty list works without a special case, because the loop simply runs zero times.

## 3. What Could Be Improved

Nothing required.

**Something to learn, not to change:** `count()` looks through the whole list every time you call it, and you call it once per sign-in. For six names this does not matter at all. For many thousands of names it could become slow. Later topics such as dictionaries offer another way.

## 4. Errors and Issues

No errors.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| 1. Create `sign_ins` with the six names | Pass | Correct values and order |
| 2. `attendees`: each name once, first-appearance order | Pass | `not in` check before `append()` |
| 3. `repeaters`: repeated names once, same order | Pass | `count()` with a `not in` check |
| 4. Print `attendees`, then `repeaters` | Pass | Correct order |
| 5. Print the extra sign-ins | Pass | Difference of the two lengths |
| 6. Do not change `sign_ins` | Pass | Only read |
| 7. Works with a different or empty list | Pass | Tested |
| Output format | Pass | Three lines, matching labels |
| Input and constraints | Pass | No `set()`, dictionaries, comprehensions, functions or imports |

## 6. Suggested Improvements or Corrected Example

No correction needed.

## 7. Concepts to Review

None.

## 8. Final Recommendation

**Ready for the next exercise.**
