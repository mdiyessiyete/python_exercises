number = int(input("Enter a number: "))

no_of_factors = 0
sum_of_factors = 0

for n in range(1, number + 1):
    if number % n == 0:
        print(f"Factor: {n}")
        no_of_factors += 1
        sum_of_factors += n

print(f"Number of factors: {no_of_factors}")
print(f"Sum of factors: {sum_of_factors}")

if no_of_factors != 2:
    print("Not prime")
else:
    print("Prime")