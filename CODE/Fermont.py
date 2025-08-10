import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import os

# Ensure folder exists
os.makedirs('stories', exist_ok=True)

sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_csv("Fremont_Bridge_Bicycle_Counter.csv")
df.head()
df.info()
df = df.rename(columns={
    'Fremont Bridge Sidewalks, south of N 34th St Total': 'Total',
    'Fremont Bridge Sidewalks, south of N 34th St Cyclist East Sidewalk': 'East',
    'Fremont Bridge Sidewalks, south of N 34th St Cyclist West Sidewalk': 'West'
})
print("Dataset Shape:", df.shape)
print("\nColumn-wise missing values:\n", df.isnull().sum())
print("\nSummary Statistics:\n", df.describe())
df['Month'] = df['Date'].dt.to_period('M')
monthly = df.groupby('Month')['Total'].sum()

monthly.plot(kind='line', marker='o', figsize=(12,6), title='Monthly Total Bicycle Counts')
plt.ylabel('Total Bikes')
plt.xticks(rotation=45)
plt.grid()
plt.tight_layout()
plt.show()
print(df.columns)
df['Weekday'] = df['Date'].dt.day_name()
weekday_avg = df.groupby('Weekday')['Total'].mean().reindex(
    ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
)

weekday_avg.plot(kind='bar', color='skyblue', title='Average Bike Counts by Weekday')
plt.ylabel('Average Bikes')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
sidewalk_avg = df[['East', 'West']].mean()

sidewalk_avg.plot(kind='pie', autopct='%1.1f%%', startangle=90, title='East vs West Sidewalk Usage')
plt.ylabel('')
plt.tight_layout()
plt.show()
mean_total = df['Total'].mean()
median_total = df['Total'].median()
max_total = df['Total'].max()
min_total = df['Total'].min()

print(f"Mean Total Bikes: {mean_total:.2f}")
print(f"Median Total Bikes: {median_total}")
print(f"Max Total Bikes in a day: {max_total}")
print(f"Min Total Bikes in a day: {min_total}")
story = f"""
🚲 **Fremont Bridge Bicycle Traffic Analysis**

📅 **Monthly Trends**:
Monthly bike counts showed noticeable variation, with peaks in warmer months—indicating seasonality in biking behavior.

📆 **Weekday Preferences**:
Weekday trends reveal that biking is more prominent on weekdays, especially on **{weekday_avg.idxmax()}**, suggesting commuting usage.

🧍 **Sidewalk Preferences**:
More bikes used the **{sidewalk_avg.idxmax()} sidewalk**, accounting for {sidewalk_avg.max() / sidewalk_avg.sum() * 100:.1f}% of all traffic.

📊 **Overall Stats**:
- Average daily bikes: {mean_total:.2f}
- Median daily bikes: {median_total}
- Highest daily count: {max_total}
- Lowest daily count: {min_total}
"""

print(story)
with open('stories/Fermont_story.txt', 'w', encoding='utf-8') as f:
    f.write(story)

