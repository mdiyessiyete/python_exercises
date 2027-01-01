# Exercise Feedback: For Loops Medium 10 (20 of 35), Relay Team Winner

## 1. Overall Assessment

**Partially correct. Needs revision.** The team totals are correct, but the program always announces the **last** team as the winner.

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

print(f"Winner: Team {team} with {shortest_time} seconds")
```

## 2. What You Did Correctly

- `total_team_time = 0` is inside the outer loop, so each team starts fresh.
- Each time is added inside the inner loop.
- Starting with `None` is right, because there is no maximum time.
- Your condition uses `<`, which keeps the earlier team on a tie.

## 3. What Could Be Improved

Nothing optional for now. Fix the errors first.

## 4. Errors and Issues

**Issue A: the comparison is outside the outer loop.** The `if` starts at the left edge, so it runs **once**, after all teams are done. By then `total_team_time` holds only the last team's total.

**Find:**

```python
    print(f"Team {team} total: {total_team_time} seconds")

if shortest_time is None or total_team_time < shortest_time:
        shortest_time = total_team_time
        fastest_team = team
```

**Replace** with:

```python
    print(f"Team {team} total: {total_team_time} seconds")

    if shortest_time is None or total_team_time < shortest_time:
        shortest_time = total_team_time
        fastest_team = team
```

**Issue B: the wrong variable is printed.** `team` is the loop variable, which ends as the last team number. The winner is stored in `fastest_team`.

**Find:**

```python
print(f"Winner: Team {team} with {shortest_time} seconds")
```

**Replace** with:

```python
print(f"Winner: Team {fastest_team} with {shortest_time} seconds")
```

## 5. Requirements Checklist

| Requirement | Result | Explanation |
|---|---|---|
| Two opening prompts, converted to whole numbers | Pass | Match exactly |
| Outer loop for teams, inner loop for runners | Pass | Correctly nested |
| Time prompt with team and runner from 1 | Pass | Matches exactly |
| Add team total inside the inner loop | Pass | Correct |
| `Team T total: X seconds` after each team | Pass | Matches |
| Smallest total wins, earlier team on a tie | Needs work | Only the last team is compared |
| Winner line once, at the end | Needs work | Shows the last team |
| No `min()`, `sum()`, `sorted()`, `while`, lists or your own functions | Pass | None used |

**Test output:** none was sent. From the code, Example 2 would look correct because it has only one team. Example 1 would print `Winner: Team 3 with 585 seconds` instead of Team 2.

## 6. Suggested Improvements or Corrected Example

Apply the two changes in section 4. Your approach stays the same.

## 7. Concepts to Review

- **Indentation sets how often a line runs:** once per runner, once per team, or once in total.
- **Loop variable and saved result:** `team` says where the loop is; `fastest_team` remembers the best one found.
- **Testing:** use a case where the winner is not the last team.

## 8. Final Recommendation

**Revise and resubmit.** Run both examples and send the code with the output.

## Progress Record

| Item | Status |
|---|---|
| Topic | Python `for` loops |
| Level | Medium |
| Completed | 15 of 35 (Exercises 01, 02, 03, 05 to 13, 16, 18 and 19) |
| Needs revision | Exercises 04, 14, 15, 17 and 20 |
| Demonstrated well | Nested loops, per-group totals, `None` starting values |
| Practice again | Indentation level, printing the saved result, running all examples |
