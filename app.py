import streamlit as st
import pandas as pd

st.title("📊 Sales Summary Dashboard")
st.subheader("Interactive sales data filtered by product category")

data = {
    "Product": [
        "Laptop", "Mouse", "Keyboard", "Monitor", "Headphones",
        "Webcam", "USB Hub", "Desk Chair", "Notebook", "Pen Set"
    ],
    "Category": [
        "Electronics", "Electronics", "Electronics", "Electronics", "Electronics",
        "Electronics", "Accessories", "Furniture", "Stationery", "Stationery"
    ],
    "Sales": [1200, 250, 400, 800, 350, 180, 120, 950, 60, 40]
}

df = pd.DataFrame(data)

st.sidebar.header("🔍 Filter Options")
categories = ["All"] + sorted(df["Category"].unique().tolist())
selected_category = st.sidebar.selectbox("Select a Category", categories)

if selected_category == "All":
    filtered_df = df
else:
    filtered_df = df[df["Category"] == selected_category]

filtered_df = filtered_df.sort_values(by="Sales", ascending=False)

st.subheader(f"Sales Data — {selected_category}")

if filtered_df.empty:
    st.warning("No data available")
else:
    st.dataframe(filtered_df, use_container_width=True)

# Metrics
total_sales = filtered_df["Sales"].sum()
avg_sales = filtered_df["Sales"].mean()

col1, col2 = st.columns(2)
col1.metric("Total Sales", total_sales)
col2.metric("Average Sales", round(avg_sales, 2))

# Chart
st.subheader("Sales Comparison")
chart_data = filtered_df.set_index("Product")["Sales"]
st.bar_chart(chart_data)

# Download
csv = filtered_df.to_csv(index=False).encode('utf-8')
st.download_button("Download CSV", csv, "sales_data.csv", "text/csv")