import random

# Example topic: Country capital

print("Welcome to the Country Capital Quiz!")

capital_list = {
    "What is the capital of the USA?": "Washington DC",
    "What is the capital of Canada?": "Ottawa",
    "What is the capital of France?": "Paris",
    "What is the capital of Germany?": "Berlin",
    "What is the capital of Japan?": "Tokyo",
    "What is the capital of India?": "New Delhi",
    "What is the capital of Brazil?": "Brasília",
    "What is the capital of Australia?": "Canberra",
    "What is the capital of Russia?": "Moscow",
    "What is the capital of China?": "Beijing",
    "What is the capital of South Africa?": "Pretoria",
    "What is the capital of Italy?": "Rome",
    "What is the capital of Spain?": "Madrid",
    "What is the capital of Mexico?": "Mexico City",
    "What is the capital of Egypt?": "Cairo",
    "What is the capital of Argentina?": "Buenos Aires",
    "What is the capital of South Korea?": "Seoul",
}

currentKey = random.choice(list(capital_list.keys()))

print(currentKey)

answer = input("What is your answer?  ")

if (answer == capital_list[currentKey]):
    print("Correct!")
else:
    print("Incorrect! The correct answer is: " + capital_list[currentKey])