training_log = input("Enter training log: ")

run_days = 0
rest_days = 0
streak = 0
longest = 0

for entry in training_log:
    if entry == "R":
        run_days += 1
        streak += 1
    elif entry == "X":
        rest_days += 1
        streak = 0
        
    if longest < streak:
        longest = streak
        

print(f"Run days: {run_days}")
print(f"Rest days: {rest_days}")
print(f"Longest streak: {longest}")

