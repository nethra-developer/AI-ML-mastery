def add(x,y):
    return x + y

def subtract(x,y):
    return(x - y)

def multiply(x,y):
    return(x*y)

def divide(x,y):
    return(x/y)

x = float(input("Enter your first number: "))
y = float(input("Enter your second number: "))

print(f"{x} + {y} = {add(x,y):.2f}")
print(f"{x} - {y} = {subtract(x,y):.2f}")
print(f"{x} * {y} = {multiply(x,y):.2f}")
print(f"{x} / {y} = {divide(x,y):.2f}")



