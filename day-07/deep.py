answer = input("What is your answer? ")
cleaned_answer = answer.strip().lower()

match cleaned_answer:
    case '42'|'forty-two'|'forty two':
        print("Yes")
    case _:
        print("No")

