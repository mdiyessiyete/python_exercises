# Exercise Feedback: For Loops Medium 10 (20 of 35), Relay Team Winner (Revision)

## 1. Overall Assessment

**Correct. Completed.** Both errors are fixed, and your output matches Example 1, including the tie between Teams 2 and 3.

## Your Submission

```python
teams = int(input("Enter number of teams: "))
runners = int(input("Enter runners per team: "))

shortest_time = None
fastest_team = None

for team in range(1, teams + 1):
    total_team_time = 0
    for runner in range(1, runners + 1):
        runner_time = int(input(f"Team {team}, runner {runner} time in seconds: "))
        total_team_time += runner_time
    print(f"Team {team} total: {total_team_time} seconds")

    if shortest_time is None or total_team_time < shortest_time:
            shortest_time = total_team_time
            fastest_team = team

print(f"Winner: Team {fastest_team} with {shortest_time} seconds")
```

## 2. What You Did Correctly

- The comparison is now in the outer loop, so every team is checked once.
- You print `fastest_team`, the saved result, instead of the loop variable.
- `<` keeps Team 2 ahead when Team 3 has the same total.

## 3. What Could Be Improved (optional)

The two lines inside your `if` are indented 8 spaces past it. Python accepts this because they match each other, but the usual style is 4 spaces per level.

**Find:**

```python
            shortest_time = total_team_time
            fastest_team = team
```

**Replace** with:

```python
        shortest_time = total_team_time
        fastest_team = team
```

## 4. Errors and Issues

No errors for the inputs this exercise allows.

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Two opening prompts, converted to whole numbers | Pass | Match exactly |
| Outer loop for teams, inner loop for runners | Pass | Correctly nested |
| Time prompt with team and runner from 1 | Pass | Matches exactly |
| Add team total inside the inner loop | Pass | Correct |
| `Team T total: X seconds` after each team | Pass | Matches |
| Smallest total wins, earlier team on a tie | Pass | Team 2 wins the tie |
| Winner line once, at the end | Pass | Format matches |
| No `min()`, `sum()`, `sorted()`, `while`, lists or your own functions | Pass | None used |

You did not send the output for Example 2. From reading the code, it will report Team 1.

## 6. Suggested Improvements or Corrected Example

No correction is required.

## 7. Concepts to Review

None required.

## 8. Final Recommendation

**Ready for the Intermediate level.** Say "next" for Intermediate Exercise 01 (21 of 35).

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium set finished, moving to Intermediate |
| Completed | 16 of 35 (Exercises 01, 02, 03, 05 to 13, 16 and 18 to 20) |
| Needs revision | Exercises 04, 14, 15 and 17 |
| Demonstrated well | Nested loops, group totals, tracking the best result, fixing indentation errors |
| Practice again | Matching required text and constraints exactly |
