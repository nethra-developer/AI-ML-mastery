secret = 7
guess = int(input("Guess the secret number: "))
tries = 1


while guess != secret:
    if guess > secret:
        print("Too high! Try again.")
    else:
        print("Too low! Try again.")
    tries += 1
    
    guess = int(input("Guess the secret number: "))
    
print(f"You have tried {tries} times.")
print("Congratulations!!! You guessed the secret number.")


    