text = input("Give some text: ")

for letter in text:
    if letter.lower() not in ["a","e","i","o","u"]:
        print(letter, end="")

