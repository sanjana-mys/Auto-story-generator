import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
sys.stdout.reconfigure(encoding='utf-8')
import os

# Ensure folder exists
os.makedirs('stories', exist_ok=True)

df = pd.read_csv("supermarket.csv")

# Convert 'Date' column to datetime
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
total_sales = df['Total'].sum()
average_rating = df['Rating'].mean().round(2)
most_common_payment = df['Payment'].value_counts().idxmax()
top_branch = df['Branch'].value_counts().idxmax()

summary_story = f"""
- Total sales made: ${total_sales:,.2f}
- Average customer rating: {average_rating}/10
- Most common payment method: {most_common_payment}
- Branch with highest number of transactions: Branch {top_branch}
"""
df['Month'] = df['Date'].dt.to_period('M')
monthly_trend = df.groupby('Month')['Total'].sum()

# Convert to string story
best_month = monthly_trend.idxmax()
monthly_trend_story = f"""
The monthly sales trend shows how sales varied over time.

- The highest sales were recorded in {best_month.strftime('%B %Y')}.
"""
top_product_line = df.groupby('Product line')['Total'].sum().sort_values(ascending=False)

top_product = top_product_line.idxmax()
top_revenue = top_product_line.max()

product_trend_story = f"""
The best-performing product line is **{top_product}** with total sales of ${top_revenue:,.2f}.

Here’s how each product line performed:

{top_product_line.to_string()}
"""
payment_counts = df['Payment'].value_counts()
top_payment = payment_counts.idxmax()

payment_story = f"""
Customers mostly preferred **{top_payment}** for their purchases.

Here’s the breakdown of payment methods:

{payment_counts.to_string()}
"""
gender_customer = pd.crosstab(df['Gender'], df['Customer type'])

dominant_gender = gender_customer.sum(axis=1).idxmax()
dominant_customer_type = gender_customer.sum().idxmax()

gender_customer_story = f"""
Among all customers, here’s how 'Member' and 'Normal' types are distributed between Male and Female:

{gender_customer.to_string()}

- Insights:
  - {dominant_gender}s made more purchases overall.
  - '{dominant_customer_type}' customers are more frequent shoppers.
"""
rating_by_product = df.groupby('Product line')['Rating'].mean().sort_values(ascending=False)

highest_rated = rating_by_product.idxmax()
highest_score = round(rating_by_product.max(), 2)

rating_story = f"""
The average customer rating across all products is {round(df['Rating'].mean(), 2)}.

- The product line with the highest average rating is **{highest_rated}** with a score of {highest_score}/10.

Here’s the full rating breakdown by product line:

{rating_by_product.to_string()}
"""

full_story = f"""
📈 **Monthly Sales Trend**
{monthly_trend_story}

💳 **Payment Preferences**
{payment_story}

🧍 **Gender & Customer Type Insights**
{gender_customer_story}

🛍️ **Top Product Line Performance**
{product_trend_story}

⭐ **Customer Rating Analysis**
{rating_story}
"""

print(full_story)

with open('stories/Supermarket_story.txt', 'w', encoding='utf-8') as f:
    f.write(full_story)
