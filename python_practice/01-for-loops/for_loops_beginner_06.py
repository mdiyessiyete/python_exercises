pace = input("Enter pace in minutes per km: ")
distance = input("Enter distance in km: ")

for km in range(1, int(distance) + 1):
    time = km * int(pace)
    print(f"Km {km}: {time} min")
print(f"Finish time: {time} min")
