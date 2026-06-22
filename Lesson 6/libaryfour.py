import random

dice1 = random.randint(1, 6)
dice2 = random.randint(1, 6)

print("Dice 1: ", dice1)
print("Dice 2: ", dice2)

fruits = ['apple', 'banana', 'mango', 'pineapple']
random.shuffle(fruits)
random_fruit = random.choice(fruits)

print("Random fruit selected: ", random_fruit)
print("Shuffled list: ", fruits)