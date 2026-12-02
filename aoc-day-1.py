import pandas as pd

df_items = pd.read_csv(
    'input-day-1.csv', header=None, usecols=[0], names=['items']
)

top_items = df_items['items'].value_counts().head(3).index.to_series().prod()

print("Top values:", top_items)
 
bottom_items = df_items['items'].value_counts(ascending=True).head(3).index.to_series().prod()

print("Bottom values:", bottom_items)