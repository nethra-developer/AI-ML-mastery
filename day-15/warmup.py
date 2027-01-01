def total(*numbers):
    return sum(numbers)

prices = [100, 50, 25]
total_price = total(*prices)
print(f"Total: {total_price}")