import pandas as pd

data = {'Countries': ['United States', 'Canada', 'Mexico'], 'Populations': [347.7, 41.7, 129]}
df = pd.DataFrame(data)
print(df.describe())

print(df.head(3)) # Prints the first ____ rows

print(df.tail(3)) # Prints the last ____ rows

print("Populations: ", df['Populations']) # Converts Population column to a list
print("Countries: ", df['Countries']) # Converts Countries column to a list