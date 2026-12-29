import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv('ml/data/transactions-synthetic.csv')
df = df.drop_duplicates()
df['clean'] = df['description'].str.lower().str.replace('[^a-z ]', '', regex=True ).str.strip()
df_train, df_test =  train_test_split(df, test_size=0.2, random_state=42)
count = df_test['clean'].isin(df_train['clean']).sum()
perc = count /len(df_test) * 100
print("Cleaned description overlap after dropping exact duplicates:")
print("Test rows whose description is also in training:", count)
print(f"Percentage of test set: {perc:.2f}%")