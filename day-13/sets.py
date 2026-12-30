cars = [
    {"model": "LC300", "company": "Toyota"},
    {"model": "Urus", "company": "Lamborghini"},
    {"model": "Hilux", "company": "Toyota"},
]

companies = set()

for car in cars:
    companies.add(car["company"])
for company in sorted(companies):
    print(company)
    

