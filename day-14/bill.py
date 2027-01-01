def total(*prices):
    return sum(prices)

prices = [100, 50, 25]

print(f"Total: {total(*prices)}")