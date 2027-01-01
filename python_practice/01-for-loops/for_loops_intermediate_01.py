laps = int(input("Enter numebr of laps: "))

fastest = None
second_fastest = None

for lap in range(1, laps + 1):
    time = int(input(f"Time for {lap} in seconds: "))
    if fastest is None or time < fastest:
        fastest = time
        if second_fastest is None or (second_fastest != fastest and second_fastest > fastest):
            second_fastest = time

print(f"Fastest: {fastest} seconds")
print(f"Second fastest: {second_fastest}")
