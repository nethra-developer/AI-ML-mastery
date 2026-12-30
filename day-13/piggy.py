balance: int = 0

def deposit(n: int) -> None :
    """Add n to the balance"""
    global balance
    balance += n
def withdraw(n: int) -> None :
    """Remove n from balance"""
    global balance
    balance -= n

deposit(100)
withdraw(30)
print(f"Balance : {balance}")
