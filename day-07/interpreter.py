while True:
    expression = input("Give an expression to get the answer: ")

    if expression.strip().lower() == "stop":
        print("Program stopped.")
        break

    x, y, z = expression.split(" ")
    x = int(x)
    z = int(z)

    match y:
        case "+":
            result = x + z
        case "-":
            result = x - z
        case "*":
            result = x * z
        case "/":
            result = x / z

    print(f"Answer = {result:.1f}")

    
