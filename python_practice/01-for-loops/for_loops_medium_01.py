days = int(input("Enter number of days: "))

total_distance = 0
total_rest_days = 0

for day in range(1, days + 1):
    if day % 3 == 0 and day % 7 == 0:
        print(f"Day {day}: Rest")
        total_rest_days += 1
    elif day % 3 == 0:
        print(f"Day {day}: Speed 5 km")
        total_distance += 5
    elif day % 7 == 0:
        print(f"Day {day}: Rest")
        total_rest_days += 1
    else:
        print(f"Day {day}: Easy 3 km")
        total_distance += 3

print(f"Total distance: {total_distance} km")
print(f"Rest days: {total_rest_days}")