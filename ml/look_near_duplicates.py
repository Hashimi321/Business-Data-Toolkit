import pandas as pd
pd.set_option('display.max_colwidth', None)

df = pd.read_csv('ml/data/transactions-synthetic.csv')
df = df.drop_duplicates()
df['clean'] = df['description'].str.lower().str.replace('[^a-z ]', '', regex=True ).str.strip()
print(df['clean'].nunique())
top5 = df['clean'].value_counts().head(5)
print(top5)
most_common = top5.index[0]
print(df[df['clean'] == most_common]['description'].head(5))