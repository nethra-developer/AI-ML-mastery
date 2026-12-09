def add(x,y):
    return x + y

def subtract(x,y):
    return(x - y)

def multiply(x,y):
    return(x*y)

def divide(x,y):
    return(x/y)

operation = input("Enter operation (+, -, *, /): ")

#variables
x = float(input("Enter your first number: "))
y = float(input("Enter your second number: "))

if operation == "+" :
    print(f"{x} + {y} = {add(x,y):.2f}")
elif operation == "-" :
    print(f"{x} - {y} = {subtract(x,y):.2f}")
elif operation == "*" :
    print(f"{x} * {y} = {multiply(x,y):.2f}")
elif operation == "/" :
    print(f"{x} / {y} = {divide(x,y):.2f}")    
else:
    print("Unknown operation.")


