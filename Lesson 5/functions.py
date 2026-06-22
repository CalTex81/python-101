# We will start by defining a functions that will greet the user
def greet():
    print("Hello!")

greet() # This will call the function and run it (prints "Hello!")

# Also, functions need to be defined before they are called.

name = input("What is your name? ")

def farewell(name):
    print("Goodbye, " + name + "!")

farewell(name)  # This will call the farewell function with the user's name

# We will now try a more mathematical function

def find_max(num1, num2, num3):
    if num1 > num2 and num1 > num3: # Checks if num1 is the largest
        return num1
    elif num2 > num3 and num2 > num1: #Checks if num2 is the largest
        return num2
    else: # If neither num1 nor num2 is the largest, num3 must be the largest
        return num3
    
num1 = int(input("Enter first number: ")) # Input statements to collect the three numbers
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

maximum = find_max(num1, num2, num3) # Calls function to identify the maximum number
print("The maximum number is: " + str(maximum)) # Outputs max number