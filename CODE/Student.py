import sys
sys.stdout.reconfigure(encoding='utf-8')

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('students_large.csv')
df.head()

print("Shape:", df.shape)
print("\nColumns:", df.columns)
print("\nMissing values:\n", df.isnull().sum())
df.dtypes

df.describe()

plt.figure(figsize=(8, 5))
sns.histplot(df['Marks'], bins=20, kde=True, color='skyblue')
plt.title('Distribution of Marks')
plt.xlabel('Marks')
plt.ylabel('Count')
plt.grid(True)
plt.show()

dept_avg = df.groupby('Department')['Marks'].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
dept_avg.plot(kind='bar', color='orange')
plt.title('Average Marks by Department')
plt.ylabel('Average Marks')
plt.grid(True)
plt.xticks(rotation=45)
plt.show()

year_count = df['Year'].value_counts().sort_index()

plt.figure(figsize=(8, 5))
sns.barplot(x=year_count.index, y=year_count.values, palette='Set2')
plt.title('Student Count by Academic Year')
plt.xlabel('Year')
plt.ylabel('Number of Students')
plt.grid(True)
plt.show()

plt.figure(figsize=(8, 5))
sns.histplot(df['Age'], bins=15, kde=True, color='purple')
plt.title('Age Distribution of Students')
plt.xlabel('Age')
plt.ylabel('Count')
plt.grid(True)
plt.show()

mean_marks = round(df['Marks'].mean(), 2)
median_marks = df['Marks'].median()
max_marks = df['Marks'].max()
min_marks = df['Marks'].min()

top_dept = dept_avg.idxmax()
top_score = round(dept_avg.max(), 2)

most_common_year = df['Year'].value_counts().idxmax()


import os

# Ensure folder exists
os.makedirs('stories', exist_ok=True)


story = f"""
📘 **Student Performance Story**

🎯 **Departmental Averages**:
The department with the highest average marks is **{top_dept}**, with a score of **{top_score}**. This shows strong academic performance in that area.

🎓 **Popular Year of Study**:
Most students are currently in **Year {most_common_year}**, indicating a high enrollment or retention rate in that year.

📊 **Overall Marks Insights**:
- 🧮 Average Marks: {mean_marks}
- ➗ Median Marks: {median_marks}
- 📈 Highest Marks: {max_marks}
- 📉 Lowest Marks: {min_marks}

These insights help identify both academic trends and standout performers across the student body.
"""

print(story)


with open('stories/Student_story.txt', 'w', encoding='utf-8') as f:
    f.write(story)