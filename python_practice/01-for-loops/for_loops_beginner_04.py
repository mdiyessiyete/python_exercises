number_of_days = input("Enter number of days: ")

total_distance = 0
day = 1

for km in range(1, int(number_of_days) + 1):
    print(f"Day {day}: {km} km")
    day += 1
    total_distance += km
print(f"Total Distance: {total_distance} km")