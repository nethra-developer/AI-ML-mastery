while True:
    try:
        age = int(input("Age: "))
        if age < 0 or age > 120:
            raise ValueError
    except ValueError:
        print("Please enter a valid age number.")
    else:
        print(f"Age saved: {age}")
        break
