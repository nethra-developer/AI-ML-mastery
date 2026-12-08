name = input("What is your name? ")
name = name.strip()
name = name.title()
pocket_money = float(input("How much did your parents give you as pocket money? "))

#Tells the user how much pocket money they have after 4 weeks
print(f"Hi, {name}, you have {pocket_money * 4} after 4 weeks.")
