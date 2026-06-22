def FToC(f):
    print("Converting Fahrenheit to Celsius...")
    return (f - 32) * 5.0 / 9.0

def CToF(c):
    print("Converting Celsius to Fahrenheit...")
    return (c * 9.0/ 5.0) + 32

conversion = input("Do you want to convert the temperature to F or C?: ")

if conversion == "C":
    f = float(input("Enter the temperature in Fahrenheit: "))
    c = FToC(f)
    print("Temperature in Celsius: ", c)

if conversion == "F":
    c = float(input("Enter the temperature in Celsius: "))
    f = CToF(c)
    print("Temperature in Fahrenheit: ", f)