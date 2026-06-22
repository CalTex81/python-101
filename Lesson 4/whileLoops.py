# In this program, we will repeat a word as many times as the user wants.

countUpTo = int(input("Up to what number do you want to count?: "))

# The variable "countUpTo" will store the number that the user inputs.
# camelCase is a popular naming convention for naming variables in programming.

counter = 1 # This variable will keep track of how many times we have repeated the word.

while counter <= countUpTo:
    print(counter)
    counter = counter + 1 # We increase the counter by 1 each time we repeat the word.