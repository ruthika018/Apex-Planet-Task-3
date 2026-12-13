import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load dataset
file_path = Path("data/processed/ecommerce_dashboard_data.csv")
df = pd.read_csv(file_path)

df["order_date"] = pd.to_datetime(df["order_date"])

# 1. Monthly Sales Trend
df["month"] = df["order_date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("month")["sales"].sum()

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("monthly_sales.png")
plt.close()

# 2. Category Sales
category_sales = df.groupby("category")["sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.savefig("category_sales.png")
plt.close()

# 3. Regional Sales
region_sales = df.groupby("region")["sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.savefig("regional_sales.png")
plt.close()

print("Visualization script is ready.")
