n = input("Enter the number you want to find the factorial of: ")

i = 2;
product = 1

while i <= int(n):
    product = product * i
    i = i + 1

print(product)