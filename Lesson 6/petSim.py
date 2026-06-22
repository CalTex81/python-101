import random

class Pet:
    def __init__(self, name, animal_type): # Initially sets up basic information that all pets will have
        self.name = name
        self.animal_type = animal_type
        self.hunger = 75
        self.tiredness = 60

    def speak(self): # Allows the pet to make a sound based on which animal it is
        if self.animal_type.lower() == "dog": # Checks if the animal is a dog and barks if it is
            print("Woof!")
        elif self.animal_type.lower() == "cat": # Checks if the animal is a cat and meows if it is
            print("Meow!")
        else:
            print("Error!")
            return 0
    
    def eat(self): # Allows the pet to eat if it is hungry enough (above 50 hunger)
        if self.hunger > 50:
            self.hunger -= 25
            print(f"{self.name} is eating.") # Tells the user that the pet is eating usinng a printF statement
        else:
            print(f"{self.name} is not hungry.")

    def sleep(self): # Allows the pet to sleep (reducing tiredness)
        if self.tiredness > 50: # Allows the pet to sleep if it is tired enough (above 50 tiredness)
            self.tiredness -= 30
            print(f"{self.name} is sleeping.") # Tells the user that the pet is sleeping using a printF statement
        else:
            print(f"{self.name} is not tired.")

# Now that the class and its methods have been defined, we can create an instance of the class and interact with it


my_pet = Pet("Timmy", "Dog") # Creates an instance of the Pet class with the name "Timmy" and the animal type "Dog"

# my_pet.speak()
# my_pet.eat()
# my_pet.sleep()

#--------------------------------------------------

animal_type = input("What type of animal would you like to have? (Dog or Cat): ") # Asks the user what type of animal they would like to have
name = input("What would you like to name your animal?: ") # Asks the user what they would like to name their animal

while True:
    print("What would you like your pet to do?")
    print("1. Speak")
    print("2. Eat")
    print("3. Sleep")
    print("4. Exit")

    choice = input("What's your choice (1, 2, 3, 4)?: ")

    if choice == '1':
        my_pet.speak()
    elif choice == '2':
        my_pet.eat()
    elif choice == '3':
        my_pet.sleep()
    elif choice == '4':
        print("Exiting the program...")
        break 