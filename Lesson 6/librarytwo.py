import pandas as pd

data = {'Countries': ['United States', 'Canada', 'Mexico'], 'Populations (in M)': [347.7, 41.7, 129]}
df = pd.DataFrame(data)
# print(df.describe())

print(df.tail(2))