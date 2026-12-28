def convert(fraction):
    x,y = fraction.split("/")
    x = int(x)
    y = int(y)
    percent = round(x/y*100)
    if x < 0 or x > y:
        raise ValueError
    return percent

def gauge(percentage):
    if percentage <= 1:
      return "E"
    elif percentage >= 99:
     return "F"
    else:
     return (f"{percentage}%")

def main():
    while True:

        try:
            fraction = input("Fraction: ")
            percentage = convert(fraction)
            break
        except (ValueError, ZeroDivisionError):
            pass

    print(gauge(percentage))

if __name__ == "__main__":
   main()

        