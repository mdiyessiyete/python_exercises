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
    

