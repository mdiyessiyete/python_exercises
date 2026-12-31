bib_code = input("Enter bib code: ")

uppercase_qty = 0
lowercase_qty = 0
digit_qty = 0
others_qty = 0
digit_total = 0

for character in bib_code:
    if character.isupper():
        uppercase_qty += 1
    elif character.islower():
        lowercase_qty += 1
    elif character.isdigit():
        digit_qty += 1
        digit = int(character)
        digit_total += digit
    else:
        others_qty += 1


        

print(f"Uppercase: {uppercase_qty}")
print(f"Lowercase: {lowercase_qty}")
print(f"Digits: {digit_qty}")
print(f"Other: {others_qty}")
print(f"Digit sum: {digit_total}")