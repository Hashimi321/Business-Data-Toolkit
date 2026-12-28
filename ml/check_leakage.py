import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv('ml/data/transactions-synthetic.csv')

df_train, df_test =  train_test_split(df, test_size=0.2, random_state=42)
count = df_test['description'].isin(df_train['description']).sum()
perc = count /len(df_test) * 100
print("Before dropping the duplicates")
print("Test rows whose description is also in training", count)
print("Percentage of test set:", perc)

df = df.drop_duplicates()
df_train, df_test =  train_test_split(df, test_size=0.2, random_state=42)
count = df_test['description'].isin(df_train['description']).sum()
perc = count /len(df_test) * 100
print("After dropping the duplicates")
print("Test rows whose description is also in training:", count)
print("Percentage of test set:", perc)