points = [12, 7, 15]

score = int(input("New score: "))
points.append(score)
print(f"All scores: {points}")

lowest_score = min(points)
points.remove(lowest_score)
print(f"Kept scores: {points}")

top_two = sorted(points, reverse=True)[:2]
print(f"Top two: {top_two}")

total = sum(points)
print(f"Total: {total}")