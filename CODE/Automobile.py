import sys
sys.stdout.reconfigure(encoding='utf-8')


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("Automobile_data.csv")

# Show first 5 rows
df.head()
# Check column names and info
print(df.columns)
df.info()
import numpy as np

df.replace('?', np.nan, inplace=True)
df.isnull().sum()
# Convert numeric columns from string to float/int
numeric_cols = ['price', 'bore', 'stroke', 'horsepower', 'peak-rpm']

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df[numeric_cols].dtypes

df_clean = df.dropna()
df_clean.shape
df_clean.describe()
plt.figure(figsize=(8,5))
sns.histplot(df_clean['price'], kde=True, color='teal')
plt.title('Price Distribution of Automobiles')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(data=df_clean, x='engine-size', y='price', hue='fuel-type')
plt.title('Engine Size vs Price')
plt.grid(True)
plt.tight_layout()
plt.show()

avg_price_make = df_clean.groupby('make')['price'].mean().sort_values(ascending=False)

plt.figure(figsize=(10,6))
avg_price_make.plot(kind='bar', color='purple')
plt.title('Average Price by Make')
plt.ylabel('Average Price')
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,8))
sns.heatmap(df_clean.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title('Correlation Between Numeric Features')
plt.tight_layout()
plt.show()


# Bar chart: Top 5 manufacturers with most car models
df['make'].value_counts().head(5).plot(kind='bar', color='skyblue', figsize=(8,5), title='Top 5 Car Manufacturers by Model Count')
plt.xlabel('Manufacturer')
plt.ylabel('Number of Models')
plt.grid(axis='y')
plt.tight_layout()
plt.show()

# Pie chart: Fuel type distribution
df['fuel-type'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=90, title='Fuel Type Distribution', figsize=(6,6), colors=['#FF9999','#66B2FF','#99FF99'])
plt.ylabel('')
plt.tight_layout()
plt.show()

# Then print the story

import os

# Ensure folder exists
os.makedirs('stories', exist_ok=True)


story = f"""
 **Automobile Dataset Summary**

 **Manufacturer Insights**:
The dataset is dominated by manufacturers like **{df['make'].value_counts().idxmax()}**, producing the highest number of models.

 **Fuel Type Trends**:
Most cars run on **{df['fuel-type'].value_counts().idxmax()}**, showcasing prevalent fuel preferences in the market.

 **Price Overview**:
- Average price: ${df['price'].mean():,.2f}
- Most expensive car: ${df['price'].max():,}
- Cheapest car: ${df['price'].min():,}

 **Engine & Performance**:
- Average horsepower: {df['horsepower'].mean():.2f} HP
- Average city mileage: {df['city-mpg'].mean():.2f} mpg

This summary gives a crisp overview of automotive trends from the dataset—ideal for business analysts or auto market researchers.
"""

print(story)

# Save to automobile story file
with open('stories/automobile_story.txt', 'w', encoding='utf-8') as f:
    f.write(story)