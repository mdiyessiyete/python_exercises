# given
items = ["notebook", "pen", "eraser"]
prices = [45, 12, 8]
quantities = [2, 5, 1]

# empty list
line_totals = []

for i in range(len(items)):
    total = prices[i] * quantities[i]
    line_totals.append(total)

for i in range(len(items)):
    print(f"{items[i]}: {line_totals[i]}")

print(f"Line totals: {line_totals}")
print(f"Grand total: {sum(line_totals)}")

biggest_expense = max(line_totals)
index_biggest_expense = line_totals.index(biggest_expense)
print(f"Biggest expense: {items[index_biggest_expense]} ({biggest_expense})")