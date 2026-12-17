prices = {"pen": 5, "book": 12, "bag": 30, "ruler": 8}

total = 0
most_expensive_item = ""
highest_price = 0

for item in prices:
    total += prices[item]
    if prices[item] > highest_price:
            highest_price = prices[item]
            most_expensive_item = item
    if prices[item] < 10:
        continue
    print(item, prices[item])
print(f"Total: {total}")
print(f"Most expensive item: {most_expensive_item}")


