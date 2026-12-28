def main():
    text = input("Give some text: ")
    print(shorten(text))
def shorten(word):
    result = ""
    for letter in word:
        if letter.lower() not in ["a","e","i","o","u"]:
            result += letter
    return result

if __name__ == "__main__":
    main()



