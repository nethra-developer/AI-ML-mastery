prices = {"pen": 20, "book": 60, "bag": 450, "eraser": 5}

total = 0
most_expensive_price = 0
most_expensive_item = ""

for item in prices:
    total += prices[item]
    if prices[item] < 10:
        continue
    print(item, prices[item])
    if prices[item] > most_expensive_price:
        most_expensive_price = prices[item]
        most_expensive_item = item

print(f"Total: {total} and most expensive item: {most_expensive_item}")

