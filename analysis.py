import pandas as pd

# Load the dataset
df = pd.read_csv("data/Sample - Superstore.csv", encoding="latin1")

# -----------------------------
# KPI 1: Total Sales
# -----------------------------
total_sales = df["Sales"].sum()

# KPI 2: Total Profit
total_profit = df["Profit"].sum()

# KPI 3: Total Orders
total_orders = df["Order ID"].nunique()

# KPI 4: Average Order Value
average_order_value = total_sales / total_orders

# Display KPIs
print("=" * 40)
print("E-COMMERCE SALES DASHBOARD KPIs")
print("=" * 40)

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Average Order Value: ${average_order_value:,.2f}")