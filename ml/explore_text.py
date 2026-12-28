import pandas as pd

df = pd.read_csv('ml/data/transactions-synthetic.csv')

print("Number of Rows and Columns before removing Duplicates:", df.shape)                                         
print("Number of Duplicate Rows:", df.duplicated().sum())                              

df = df.drop_duplicates()                                 
print("Number of Rows and Columns after removing Duplicates:", df.shape)
print("Rows per category after removing Duplicates:")
print(df['category'].value_counts())                      