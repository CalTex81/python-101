# Tuples can hold multiple values, but for this example, we will use two (coordinates).

point = (1, 1)

# We can single out the coordinates by using the index.

x_coordinate = point[0]
y_coordinate = point[1]

# We can also use tuples to hold colors.

red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)

# We can declare the values for the colors again to assign this name to a new tuple (the original tuple is unchanged).

blue = (1, 1, 255)

print(blue)

blue[1] = 2;

print(blue)

 # This code above causes an error because tuples cannot be changed after they are created (only overwritten).