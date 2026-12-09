from random import *
random_num, guesses = randint(1, 100), 0
while guesses < 5:
    guesses += 1
    guess = input("Guess the random number\n\t:")
    if int(guess) < random_num: print(f"Guess was too low, {5 - guesses} guesses remaining")
    elif int(guess) > random_num: print(f"Guess was too high, {5 - guesses} guesses remaining")
    else:
        print(f"Congrats, the number was {random_num}")
        break
if guesses == 5 and int(guess) != random_num: print("You ran out of guesses")
