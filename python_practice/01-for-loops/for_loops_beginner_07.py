laps = int(input("Enter number of laps: "))

total_time = 0
for lap in range(1, laps + 1):
    time = int(input(f"Time for lap {lap} in seconds: "))
    total_time += time
print(f"Total time: {total_time} seconds")