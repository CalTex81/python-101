car_info = {

    "Make" : "Ford",
    "Model" : "Mustang",
    "Year" : 2025,
    "Color" : {"Primary": "Blue", "Stripes" : "White"},

}

# Above we have just defined a dictionary with some information about a car.

# We can access the values in the dictionary using the keys.
# For this example, we will let the user input the key they want to access.

keyToAccess = input("Enter the key you want to access (Make, Model, Year, Color): ")

print(car_info[keyToAccess])

# If we have the key as "Color", we can access the nested dictionary as well.

if keyToAccess == "Color":
    colorKey = input("Enter the color key you want to access (Primary, Stripes): ")
    print(car_info["Color"][colorKey])