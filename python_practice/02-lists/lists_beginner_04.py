queue = ["Ana", "Ben", "Carlo", "Dina"]

print(f"Starting queue: {queue}")

queue.remove("Ben")
last_item = queue.pop()
print(f"Left from the end: {last_item}")
print(f"Remaining queue: {queue}")
print(f"People left: {len(queue)}")