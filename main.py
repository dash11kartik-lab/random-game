import random
playing =True
number=str(random.randint(0,9))
print("I will generate a number from 0 to 9 and you have to guess the number one digit at a time")
print("The game ends when you get 1")
while playing:
    guess=input("give me your best guess ")
    if number==guess:
        print("You have won the game")
        print("The number was",number)
        break
    else:
        print("your guess wasnt correct, try again")
