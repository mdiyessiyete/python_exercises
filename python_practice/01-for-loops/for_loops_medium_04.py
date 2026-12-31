sets = int(input("Enter number of sets: "))
reps = int(input("Enter reps per set: "))
distance = int(input("Enter distance per rep in meters: "))

total_distance = 0
for set_number in range(1, sets + 1):
    for rep in range(1, reps + 1):
        print(f"Set {set}, Rep {rep}: {distance} m")
        total_distance += distance
    if set != sets:
        print("Rest")
    
print(f"Total distance: {total_distance} m")