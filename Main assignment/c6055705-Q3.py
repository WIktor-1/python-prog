#import randint from random module as its the only function required
from random import randint

#Generate a random number between 1 and 100 as the variable "random_num"
random_num = randint(1, 100)

#Loop for exactly 5 guesses
for guesses in range(1, 6):
    #User must be required to input an integer value within the range of 1 to 100 for the game to proceed further, this is just error prevention
    while (guess := input("Guess the random number\n\t:")).isdigit() == 0: print("Guess must be an integer between 1 and 100")
    
    #Provide feedback for whether or not the guess was too high, too low or perfectly guessed, as well as the numebr of remaining geusses the user has
    if int(guess) < random_num: print(f"Guess was too low, {5 - guesses} guesses remaining")
    elif int(guess) > random_num: print(f"Guess was too high, {5 - guesses} guesses remaining")
    else:
        print(f"Congrats, the number was {random_num}")
        #End looping if guess is correct
        break
    
#Provide feedback when loop ends, could have either ended with a right guess or a wrong guess
if guesses == 5 and int(guess) != random_num: print("You ran out of guesses")
