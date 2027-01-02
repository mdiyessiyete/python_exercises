times = [42, 37, 51, 33, 46]
ranked = sorted(times)

print(f"Original: {times}")
print(f"Ranked: {ranked}")
print(f"Two fastest: {ranked[:2]}")
times.sort(reverse=True)
print(f"Slowest first: {times}")