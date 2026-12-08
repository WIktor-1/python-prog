from random import *
random_num, guesses = randint(1, 100), 0
while guesses < 5:
    guesses += 1
    guess = input("GUESS THE NUMBER\n\t:")
    if int(guess) < random_num: print("too low")
    elif int(guess) > random_num: print("too high")
    else: print(f"WELL DONE, the number was {random_num}")
print("you ran out of guesses")
