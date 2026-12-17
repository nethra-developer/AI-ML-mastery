while True:
    try:
        n = int(input("Number: "))
        if n < 0:
            raise ValueError("Negative number")
    except ValueError:
        print("Please enter a whole numbeer that is 0 or more.")
    else:
        print(f"You gave {n}")
        break
try:
    print(100/n)
except ZeroDivisionError:
    print("Can not divide by zero.")

