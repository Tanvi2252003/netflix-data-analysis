import pandas as pd
import matplotlib.pyplot as plt

# load dataset
df = pd.read_csv("netflix_titles.csv")

# show first 5 rows
print(df.head())

# dataset info
print(df.info())
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Not Rated')

# convert date
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# extract year
df['year_added'] = df['date_added'].dt.year

# check null again
print(df.isnull().sum())

df.to_csv("netflix_cleaned.csv", index=False)