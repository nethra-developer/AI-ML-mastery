total_bill = float(input("Enter your total bill sir: "))
people = int(input("How many people are sharing the bill? "))
tip_percentage = float(input("What percentage of tip are you willing to give? "))
tip_amount  =  total_bill * tip_percentage / 100
tip_amount = round(tip_amount,2)
bill_plus_tip = total_bill + tip_amount
share = bill_plus_tip / people
print(f"Tip amount is {tip_amount:,.2f}")
print(f"The total for the bill plus the tip is {bill_plus_tip:,.2f}")
print(f"Each person should pay: {share:.2f}") 




