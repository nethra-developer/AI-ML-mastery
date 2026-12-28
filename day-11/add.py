import csv

tool = input("What is your new AI tool? ")
company = input("What is the company that built  it? ")

with open("tools.csv", "a", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["tool","company"])
    writer.writerow({"tool":tool, "company":company})