import random

my_score = 0
computer_score = 0

for x in range(5) :

    number_me = random.randint(1,6)
    number_computer = random.randint(1,6)

    print(f"You:{number_me}")
    print(f"Computer:{number_computer}")

    if number_me > number_computer :
        print("You win!")
        my_score += 1
    elif number_me < number_computer :
        print("Computer wins!")
        computer_score += 1
    else:
        print("It's a tie!")

print(f"Final: You {my_score}, Computer{computer_score}")



