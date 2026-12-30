class Wallet:
    def __init__(self, money):
        self.money = money
    def __str__(self):
        return(f"Rs. {self.money}")
    def __add__(self, other):
        return Wallet(self.money+other.money)

mine = Wallet(500)
yours = Wallet(1000)
print(mine + yours)