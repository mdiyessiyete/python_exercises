laps = int(input("Enter number of laps: "))

fastest_time = None
fastest_lap = None

for lap in range(1, laps + 1):
    time = int(input(f"Time for lap {lap} in seconds: "))
    if fastest_time is None or time < fastest_time:
        fastest_time = time
        if fastest_lap != lap:
            fastest_lap = lap

print(f"Fastest lap: lap {fastest_lap} at {fastest_time} seconds")