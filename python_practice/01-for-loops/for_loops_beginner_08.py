word = input("Enter a word: ")
letter = input("Enter a letter: ")

count = 0
for character in word:
    if character == letter:
        count += 1

print(f"The letter {letter} appears {count} time(s) in {word}.")