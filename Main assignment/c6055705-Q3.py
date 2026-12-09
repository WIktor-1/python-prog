from random import randint
random_num = randint(1, 100)
for guesses in range(1, 6):
    while (guess := input("Guess the random number\n\t:")).isdigit() == 0: print("Guess must be an integer between 1 and 100")
    if int(guess) < random_num: print(f"Guess was too low, {5 - guesses} guesses remaining")
    elif int(guess) > random_num: print(f"Guess was too high, {5 - guesses} guesses remaining")
    else:
        print(f"Congrats, the number was {random_num}")
        break
if guesses == 5 and int(guess) != random_num: print("You ran out of guesses")
