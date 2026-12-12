import pandas as pd

data = {'Customer': ['C1', 'C2', 'C3', 'C4', 'C5', 'C6'],
        'Region': ['North', 'South', 'North', 'East', 'South', 'North'],
        'Channel': ['Online', 'Store', 'Online', 'Online', 'Store', 'Store'],
        'Spend': [120, 80, None, 200, 60, 150],
        'Visits': [4, 2, 3, 6, 1, 5]}

df = pd.DataFrame(data)

print(df)