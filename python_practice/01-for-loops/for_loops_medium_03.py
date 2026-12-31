laps = int(input("Enter number of laps: "))

first_half = 0
second_half = 0

for lap in range(1, laps + 1):
    half = laps // 2
    time = int(input(f"Time for lap {lap} in seconds: "))

    if lap <= half:
        first_half += time
    else:
        second_half += time

print(f"First half: {first_half} seconds")
print(f"Second half: {second_half} seconds")

if second_half < first_half:
    print("Negative split")
elif second_half > first_half:
    print("Positive split")
else:
    print("Even split")