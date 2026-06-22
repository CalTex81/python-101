# One great example of a list is a shopping list.
# We will create a shopping list and add items to it (and remove items after they are bought).

shopping_list = ["milk", "eggs"]

print (shopping_list)

print ("The first thing we need to buy is " + shopping_list[0] + ".")

# We need to put the index as 0 to get the first item because computers start counting at 0.

# Let's say we also need to get some bread.

shopping_list.append ("bread")

# The above command adds "bread" to the end of the shopping list.

# Let's say we got the milk, so we can remove it from the list.

shopping_list.remove("milk")

# This removes the term "milk" from the list.

print (shopping_list)

# If we want to replace the eggs with some cheese, we can replace that item in the list.

shopping_list[1] = "cheese"

# We have replaced the item at index 1 (which is "eggs") with "cheese".

print (shopping_list)

# If we want to see how many items are in the shopping list, we can use the len() function.

print(len(shopping_list))