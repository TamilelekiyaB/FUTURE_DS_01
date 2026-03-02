import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv("sales_data.csv")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Month'] = df['Order_Date'].dt.month_name()

# ----------------------------
# 1️⃣ Executive KPIs
# ----------------------------
total_revenue = df['Revenue'].sum()
total_profit = df['Profit'].sum()
profit_margin = (total_profit / total_revenue) * 100

print("Total Revenue:", total_revenue)
print("Total Profit:", total_profit)
print("Profit Margin %:", round(profit_margin,2))

# ----------------------------
# 2️⃣ Heatmap: Region vs Month Revenue
# ----------------------------
pivot = pd.pivot_table(df, values='Revenue',
                       index='Region',
                       columns=df['Order_Date'].dt.month,
                       aggfunc='sum')

plt.figure()
plt.imshow(pivot, aspect='auto')
plt.title("Heatmap: Region vs Month Revenue")
plt.xticks(range(len(pivot.columns)), pivot.columns)
plt.yticks(range(len(pivot.index)), pivot.index)
plt.colorbar()
plt.show()

# ----------------------------
# 3️⃣ Bubble Chart: Revenue vs Profit
# ----------------------------
plt.figure()
plt.scatter(df['Revenue'], df['Profit'], s=df['Quantity']*50)
plt.title("Bubble Chart: Revenue vs Profit")
plt.xlabel("Revenue")
plt.ylabel("Profit")
plt.show()

# ----------------------------
# 4️⃣ Category Profit Margin Chart
# ----------------------------
category = df.groupby('Category').agg({'Revenue':'sum','Profit':'sum'})
category['Margin'] = category['Profit']/category['Revenue']*100

plt.figure()
category['Margin'].plot(kind='bar')
plt.title("Profit Margin by Category")
plt.ylabel("Profit Margin %")
plt.show()

# ----------------------------
# 5️⃣ Pareto Analysis (80/20 Rule)
# ----------------------------
product_sales = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False)
cumulative = product_sales.cumsum()/product_sales.sum()*100

fig, ax1 = plt.subplots()
product_sales.plot(kind='bar', ax=ax1)
ax2 = ax1.twinx()
cumulative.plot(color='black', marker='o', ax=ax2)
ax2.set_ylabel("Cumulative %")
plt.title("Pareto Analysis of Products")
plt.show()

# ----------------------------
# 6️⃣ Seasonal Revenue Trend
# ----------------------------
monthly_revenue = df.groupby(df['Order_Date'].dt.month)['Revenue'].sum()

plt.figure()
monthly_revenue.plot(marker='o')
plt.title("Seasonal Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()

print("Analysis Completed.")