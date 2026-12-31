weeks = int(input("Enter number of weeks: "))
runs = int(input("Enter runs per week: "))

grand_total = 0
for week in range(1, weeks + 1):
    weekly_total = 0
    for run in range(1, runs + 1):
        distance = int(input(f"Week {week}, run {run} distance in km: "))
        weekly_total += distance
        grand_total += distance
    print(f"Week {week} total: {weekly_total} km")
print(f"Grand total: {grand_total} km")