def fahrenheitToCelsius(fahrenheit): # Function to convert Fahrenheit to Celsius
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5.0 / 9.0

def celsiusToFahrenheit(celsius): # Function to convert Celsius to Fahrenheit
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9.0 / 5.0) + 32

conversion = input ("Do you want to convert the temperature to Fahrenheit or Celsius? (F/C): ").upper()
if conversion == "C":
    fahrenheit = float(input("Enter the temperature in Fahrenheit: "))
    celsius = fahrenheitToCelsius(fahrenheit)
    print("The tmperature in Celsius is: ", celsius)
elif conversion == "F":
    celsius = float(input("Enter the temperature in Celsius: "))
    fahrenheit = celsiusToFahrenheit(celsius)
    print("The temperature in Fahrenheit is: ", fahrenheit)