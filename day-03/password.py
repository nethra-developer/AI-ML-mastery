password = input("Enter the password: ")
attempts = 1

while password != "python":
    print("Incorrect password! Try again.")
    password = input("Enter the password: ")
    attempts += 1

print(f"Access granted! You have tried {attempts} times.")