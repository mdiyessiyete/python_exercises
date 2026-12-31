message = input("Enter message: ")

result = ""
space_qty = 0
for character in message:
    if character == " ":
        space_qty += 1
        continue
    elif character.lower() in ["a", "e", "i", "o", "u"]:
        result += "*"
    else:
        result += character
print(f"Coded: {result}")
print(f"Spaces removed: {space_qty}")
