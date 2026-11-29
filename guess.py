import random

secret=random.randint(1,20)
tries=0
print("I'm thinking of number between 1 and 20")

while True:
    guess = int(input("your guess:"))
    tries = tries + 1
    
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Correct! you got it in {tries}tries.")
        break