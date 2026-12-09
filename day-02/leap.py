year = int(input("Enter a year to check if it is a leap year or not: "))
print(year)

remainder = year % 2
print(remainder)

if remainder == 0:
    print("Even")
else:
    print("Odd")

print(year % 4 == 0 and year % 100 != 0 or year % 400 == 0)
