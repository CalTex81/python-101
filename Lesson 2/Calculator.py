firstNum = input("What is your first number? ")
operator = input("Choose an operator (+, -, *, /, %): ")
secondNum = input("What is your second number? ")

firstNum = int(firstNum)
secondNum = int(secondNum) # This code converts the input from a string to an integer because input() always returns a string.

# The above code takes the input of our two numbers and the operator.

result = 0

# We have declared a variables that we will store the result of the operation in.

if operator == "+": # Addition

    result = firstNum + secondNum

elif operator == "-": #Subtraction

    result = firstNum - secondNum

elif operator == "*": #Multiplication

    result = firstNum * secondNum

elif operator == "/": # Division that ignores the reminder and always rounds down.

    result = firstNum / secondNum

elif operator == "%": # Modulus that returns the reminder of the division.

    result = firstNum / secondNum

# Above code checks which operator was chosen and performs the appropriate operation.

print("Your result is: " + str(result)) # This piece of code prints the result of the operation after converting it to a string.

# In this print statement, we also "concatenate" a string at the beginning of the print statement so that it says a quick message before displaying the value of "result".