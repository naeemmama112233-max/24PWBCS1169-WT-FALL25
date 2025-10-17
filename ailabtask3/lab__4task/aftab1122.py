import pandas as pd

student = {
    'Name': ['Ali', 'Aftab','waleed','karman', 'Sara', 'Usman'],
    'Age': [22, 24,30,40, 20, 23],
    'City': ['Peshawar', 'Lahore', 'Karachi','chicken chowk','malakand', 'Quetta']
   , 'marks': [12,43,78,54,89,90]
    }

df = pd.DataFrame(student)
# print(df.head())
# print(df.tail())
# print (df.info())

# print (df.describe())
# df['NAME']
# df[['Name','city']]
# df.loc[0]/ df.iloc[2]
# df[df['marks']>80]
# print(df)
df['Grade'] = ['B','A','C','A'] 
df.drop('City', axis=1)
print (df.sort_values(by='Marks', ascending=False))