import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 
import warnings
warnings.filterwarnings('ignore')
df = pd.read_csv("penguins Data.csv")

# Display first few rows
df.head()

# Display dataset shape
df.shape

# Display columns names
df.columns

# Display descrptive statistics
df.describe()

# check for null values
df.isnull().sum()

# display data information
print(df.info())

# create histograms
df.hist(figsize=(12,12), layout=(5,3))

# create box and wiskers plot
df.plot(kind='box', subplots=True, layout=(6,4), figsize=(12,12))
plt.show()

# create barplot
sns.barplot(data=df, x='sex', y='chol', hue='target', palette='spring')

# Display value counts for sex columns
df['sex'].value_counts()

# Display value counts for target column
df['target'].value_counts()

# Display value counts for thal column
df['thal'].value_counts()

# create correlation heatmap
plt.figure(figsize=(20,300))
sns.heatmap(df.corr(), annot=True, cmap='terrain')

# create countplot for sex vs target
sns.countplot(x='sex', data=df, palette='husl', hue='target')

# create countplot for target
sns.countplot(x='target', palette='BuGn', data=df)

# Display countplot for ca vs target
sns.countplot(x='ca', hue='target', data=df)

