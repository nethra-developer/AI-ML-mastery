# Conversion function
def convert(text):
    return text.replace(":)", "🙂").replace(":(", "🙁")


def main():
    text = input("Type a phrase: ")
    print(convert(text))

main()