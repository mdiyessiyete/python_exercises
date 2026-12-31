height = int(input("Enter height: "))

total = 0
for row in range(1, height + 1):
    for digit in range(1, row + 1):
        print(f"{digit}", end="")
    total += digit
    print(f" = {total}")