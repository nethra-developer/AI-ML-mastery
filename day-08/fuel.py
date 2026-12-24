while True:
    try:
        fraction = input("Fraction: ")
        x,y = fraction.split("/")
        x = int(x)
        y = int(y)
        percent = round(x/y*100)
        if 0 <= x <= y:
            break
    except (ValueError, ZeroDivisionError):
        pass

if percent <= 1:
    print("E")
elif percent >= 99:
    print("F")
else:
    print(f"{percent}%")
        