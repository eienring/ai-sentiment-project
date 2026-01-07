import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("tested.csv")
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
print('')
print(df['Survived'].value_counts(normalize=True))

df['Survived'].value_counts().plot(kind='bar')
plt.title('Survived vs Not Survived')
plt.show()

df['Sex'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title('Gender Distribution')
plt.show()

print(df.groupby('Sex')['Survived'].mean())