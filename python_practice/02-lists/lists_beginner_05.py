fruits = ["mango", "banana", "papaya"]

fruit = input("Enter a fruit: ")
if fruit in fruits:
    print(f"{fruit} is already in the list.")
else:
    fruits.append(fruit)
    print(f"{fruit} was added.")

print(f"Fruits: {fruits}")
print(f"Total: {len(fruits)}")
