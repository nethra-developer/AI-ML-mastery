name = input("Name: ")

with open("names.txt", "a") as file:
    file.write(f"{name}\n")

with open("names.txt", "r") as file:
    for name in sorted(file):
        print(f"Hello, {name.rstrip()}")
