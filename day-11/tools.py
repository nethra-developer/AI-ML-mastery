import csv
tools = []

with open("tools.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        tools.append({"tool" : row['tool'], "company" : row['company']})


for t in sorted(tools, key=lambda x: x["company"]):
    print(f"{t['tool']} is made by {t['company']}.")