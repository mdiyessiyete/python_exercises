target_time = int(input("Enter target time in seconds: "))
laps = int(input("Enter number of laps: "))


laps_on_target = 0

for lap in range(1, laps + 1):
    time_lap = int(input(f"Time for lap {lap} in seconds: "))
    if time_lap <= target_time:
        print("On target")
        laps_on_target += 1
    else:
        print("Too slow")
print(f"Laps on target: {laps_on_target} of {laps}")