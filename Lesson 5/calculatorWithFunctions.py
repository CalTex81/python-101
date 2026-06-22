# This program will work as a calculator but will use function to perform operations

def add(x, y): # Function to add two numbers (x & y)
    return x + y

def subtract(x, y): # Function to subtract two numbers (x & y)
    return x - y

def multiply(x, y): # Function to multiply two numbers (x & y)
    return x * y

def divide(x, y): # Function to divide two numbers (x & y)
    if y == 0:
        return "Error! Division by zero."
    return x / y

def modulus(x, y): # Function to find the modulus of two numbers (x & y)
    return x % y

x = float(input("Enter first number: ")) # Input for first number
operation = input("Enter operation (+, -, *, /, %): ") # Input for operation
y = float(input("Enter second number: ")) # Input for second number

if (operation) == '+':
    print("Result:", add(x, y)) # Call add function
elif (operation) == '-':
    print("Result:", subtract(x, y))
elif (operation) == '*':
    print("Result:", multiply(x, y))
elif (operation) == '/':
    print("Result:", divide(x, y))
elif (operation) == '%':
    print("Result:", modulus(x, y))
else:
    print("Invalid operation! Please enter one of +, -, *, /, or %.")