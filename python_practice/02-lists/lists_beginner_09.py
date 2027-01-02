tasks = ["laundry", "study", "cook", "study"]

tasks.insert(0, "exercise")
cook_index = tasks.index("cook")
tasks.insert(cook_index, "rest")
print(f"Tasks: {tasks}")
print(f"Cook is at index: {tasks.index('cook')}")
print(f"Study sessions: {tasks.count('study')}")