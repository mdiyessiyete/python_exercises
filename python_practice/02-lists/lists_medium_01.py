scores = [88, 62, 75, 91, 70, 84]

# passing score = 75

passed = []
failed = []
pass_count = 0

for score in scores:
    if score >= 75:
        passed.append(score)
        pass_count += 1
    else:
        failed.append(score)

print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Pass count: {pass_count} of {len(scores)}")

if len(passed) == 0:
    print("Passing average: N/A")
else:
    average_passing = sum(passed)/len(passed)
    print(f"Passing average: {average_passing:.2f}")