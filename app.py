import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.linear_model import LinearRegression

# ------------------------
# Page Configuration
# ------------------------
st.set_page_config(
    page_title="E-Commerce Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# ------------------------
# Load Dataset
# ------------------------
df = pd.read_csv("data/Sample - Superstore.csv", encoding="latin1")
# Sidebar Filter
# ------------------------
# Sidebar Filters
# ------------------------

st.sidebar.title("🔎 Filters")

region = st.sidebar.selectbox(
    "Select Region",
    df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

segment = st.sidebar.multiselect(
    "Select Segment",
    df["Segment"].unique(),
    default=df["Segment"].unique()
)


df["Order Date"] = pd.to_datetime(df["Order Date"])


filtered_df = df[
    (df["Region"] == region)
    &
    (df["Category"].isin(category))
    &
    (df["Segment"].isin(segment))
]

# ------------------------
# KPIs
# ------------------------
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
average_order_value = total_sales / total_orders

# ------------------------
# Title
# ------------------------
st.title("📊 E-Commerce Sales Analytics Dashboard")

st.markdown("---")

# ------------------------
# KPI Cards
# ------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"${total_sales:,.2f}")
col2.metric("📈 Total Profit", f"${total_profit:,.2f}")
col3.metric("🛒 Total Orders", total_orders)
col4.metric("💳 Average Order Value", f"${average_order_value:,.2f}")

st.markdown("---")

# ------------------------
# Sales by Category
# ------------------------
category_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()

fig = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    title="Sales by Category"
)



# -----------------------------
# Monthly Sales Trend
# -----------------------------

filtered_df = filtered_df.copy()

filtered_df["Order Date"] = pd.to_datetime(
    filtered_df["Order Date"]
)

filtered_df["Month"] = filtered_df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = filtered_df.groupby("Month")["Sales"].sum().reset_index()

# Create line chart
fig2 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    title="Monthly Sales Trend",
    markers=True
)



# -----------------------------
# Sales Distribution (Pie Chart)
# -----------------------------

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)
category_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()

pie_chart = px.pie(
    category_sales,
    values="Sales",
    names="Category",
    title="Sales Distribution by Category",
    hole=0.4
)



# -----------------------------
# Top 10 Products by Sales
# -----------------------------

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig3 = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    color="Sales",
    title="🏆 Top 10 Best-Selling Products"
)

fig3.update_layout(yaxis={"categoryorder": "total ascending"})

# -----------------------------
# Top 10 Customers
# -----------------------------

top_customers = (
    filtered_df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig5 = px.bar(
    top_customers,
    x="Sales",
    y="Customer Name",
    orientation="h",
    color="Sales",
    title="👥 Top 10 Customers"
)

fig5.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

# -----------------------------
# Profit Analysis
# -----------------------------

profit_category = (
    filtered_df.groupby("Category")["Profit"]
    .sum()
    .reset_index()
)

profit_fig = px.bar(
    profit_category,
    x="Category",
    y="Profit",
    color="Profit",
    title="💹 Profit by Category"
)

# -----------------------------
# Dashboard Layout
# -----------------------------

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.plotly_chart(pie_chart, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    st.plotly_chart(fig2, use_container_width=True)

with col4:
    st.plotly_chart(fig3, use_container_width=True)

st.plotly_chart(fig5, use_container_width=True)
st.plotly_chart(
    profit_fig,
    use_container_width=True
)

# -----------------------------
# Top 10 Customers
# -----------------------------

top_customers = (
    filtered_df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig5 = px.bar(
    top_customers,
    x="Sales",
    y="Customer Name",
    orientation="h",
    color="Sales",
    title="👥 Top 10 Customers"
)

fig5.update_layout(
    yaxis={"categoryorder": "total ascending"}
)
# -----------------------------
# Business Insights
# -----------------------------

st.markdown("---")

st.subheader("📌 Business Insights")


best_category = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .idxmax()
)


best_product = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .idxmax()
)


st.write(
    f"""
    🏆 Best Performing Category: **{best_category}**

    ⭐ Highest Selling Product: **{best_product}**

    💰 Total Sales: **${total_sales:,.2f}**

    📈 Total Profit: **${total_profit:,.2f}**
    """
)

# -----------------------------
# Sales Prediction
# -----------------------------

st.markdown("---")

st.subheader("🤖 Future Sales Prediction")


# Prepare monthly sales data
prediction_df = filtered_df.copy()

prediction_df["Month"] = (
    prediction_df["Order Date"]
    .dt.to_period("M")
    .astype(str)
)


monthly_sales = (
    prediction_df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)


# Convert months into numbers
monthly_sales["Month_Number"] = range(
    1,
    len(monthly_sales)+1
)


# Train Model
X = monthly_sales[["Month_Number"]]

y = monthly_sales["Sales"]


model = LinearRegression()

model.fit(X, y)


# Predict next 3 months

future_months = pd.DataFrame({
    "Month_Number":[
        len(monthly_sales)+1,
        len(monthly_sales)+2,
        len(monthly_sales)+3
    ]
})


future_sales = model.predict(future_months)


forecast = pd.DataFrame({
    "Month":[
        "Next Month",
        "2nd Month",
        "3rd Month"
    ],
    "Predicted Sales":future_sales
})


forecast_chart = px.line(
    forecast,
    x="Month",
    y="Predicted Sales",
    markers=True,
    title="📈 Predicted Sales for Future Months"
)


st.plotly_chart(
    forecast_chart,
    use_container_width=True
)