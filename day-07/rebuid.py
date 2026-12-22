while True:
    try:
        age = int(input("Age: "))
        if age > 120 or age < 0:
            raise ValueError
    except ValueError:
        print("PLEASE ENTER A WHOLE NUMBER BETWEEN 0-120")
    else:
        print(f"Age saved: {age}")
        break





    
