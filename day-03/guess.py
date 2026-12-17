secret = 7
guess = int(input("Guess the secret number: "))

while guess != secret:
    if guess < secret:
        print("Too low! Try again.")
    if guess > secret:
        print("Too high! Try again.")
    guess = int(input("Guess the secret number: "))
    
print("Congratulations! You guessed the secret number.")