# This is a comment.
# It is useful for writing information about code that we don't want the computer to read.
# This information is for other humans who look at or edit out code to understand what exactly the code does

"""
This is a multi-line comment.
You can keep a lot more text in a comment efficiently with these types of comments.
"""

print("Hello World") # A popular first-time exercise of Python!

#Variables
Name = "Anish" # Example of a String
Age = 14 # Example of an Integer (int)
GPA = 4.0 # Example of a float
isEnrolled = True # Example of a boolean

# We can print variables as well.
print(Name)

# The information that the variables hold can also be printed on their own.
print(14)

# Why does the following code give us an error?
# print(true)

"""
Looking at errors when we get them are very useful.
We can use what they say to diagnose the problem and fix it.
In this case, the issue was that the computer doesn't know what 'true' means.

"""
print(True)

# Quick Project

# We will let the user input their details and we will print them out.

Name = input("Enter your name: ")

# Just to make sure this works, let's print it out


# print(Name)

Age = input("How old are you? ")

GPA = input("What is your current GPA? ")

isEnrolled = input("Are you enrolled in school? (True / False)? ")

# We can print multiple variables in the same print statement.

print(Name, Age, GPA, isEnrolled)

print("Your name is " + Name)
print("You are " + Age + " years old")
print("You have a GPA of " + GPA)
print("Status of enrolled: " + isEnrolled)

# KAHOOT TIME