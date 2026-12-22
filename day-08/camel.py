#ask
name = input("Give a name of a variable: ")

#loop
for letter in name:
    if letter.isupper():
        print("_", end="")
        print(letter.lower(), end="")
    else:
        print(letter, end="")