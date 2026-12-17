try:
    print("A")
    x = 10 / 0
    print("B")
except ValueError:
    print("C")
print("D")