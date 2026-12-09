def multiply(x,y):
    return(x * y)
def divide(x,y):
    return(x / y)

x = float(input("Enter your first number: "))
y = float(input("Enter your second number: "))

print(f"{x} * {y} = {multiply(x,y):.2f}")
print(f"{x} / {y} = {divide(x,y):.2f}")
