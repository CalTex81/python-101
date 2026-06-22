# This mini-project is a guessing game where the user has to guess a number between 1 and 10.
import random # The random module is used to generate a random number.

target = random.randint(1, 10) # Generate a random number between 1 and 10 using the random module.

# print(target)

currentGuess = 0

while currentGuess != target:  # This loop will continue until the user guesses the correct number.
    currentGuess = int(input("Guess a number between 1 and 10: "))

    if currentGuess < target:  # If the user's guess is less than the target number.
        print("Too low! Try again.")  # We tell the user that their guess is

    elif currentGuess > target:  # If the user's guess is greater than the target number.
        print("Too high! Try again.")  # We tell the user that their guess is

    else:
        print("Congratulations! You guessed the number!") # Case for if we got the number right!


# The enter while loop will keep asking the user to guess a number until they get it right.
# The if-elif-else statements check if the user's guess is too low, too high and will give hints to the user.