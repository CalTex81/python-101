# We will make a short program to check if a given number is even or odd

number = input("Enter a number: ") # Code here collects input from the user and that value will be stored in the variable 'number'

# We can now start by checking if a number is even (check the remainder when divided by 2 - if it is 0, then it is even).

if number % 2 == 0:
    print ("The number is even")

elif number % 2 == 1:
    print ("The number is odd")

else:
    print("The number is neither even nor odd")