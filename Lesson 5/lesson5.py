
def greet(): # Defining the function
    print("Hello!")

greet() # Calling the function

# name = input("What is your name? ") # Asking the user's name

# def bye(name):
    # print("Goodbye, " + name + "!")

# bye(name) # Make sure to define function before calling it

def find_max(num1, num2, num3):
    if num1 >= num2 and num1 >= num3: # Checks if num1 is greatest
        return num1
    elif num2 >= num1 and num2 >= num3: # Checks if num2 is greatest
        return num2
    else:
        return num3 # Checks if num3 is greatest

num1 = int(input("First number: "))
num2 = int(input("Second number: "))
num3 = int(input("Third number: "))

maximum = find_max(num1, num2, num3) # Calls function to run using parameters
print(str(maximum))