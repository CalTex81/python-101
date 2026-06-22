# In this program, we will find the sum of all numbers in a list.

my_list = [1, 2, 3, 4, 5]  # This is a list of numbers we want to sum up.
sum = 0

for number in my_list:  # We will go through each number in the list.
    sum += number # This is a shortcut for writing: sum = sum + number

print("The sum of the numbers in the list is:", sum)  # Finally, we print the total sum.