import streamlit as st
import pandas as pd

st.set_page_config(page_title="APL Logistics Profitability Dashboard", layout="wide")

df = pd.read_csv('https://drive.google.com/uc?export=download&id=1kgp-0YgmLzTKJNoKnfoAyEMU3e7IiTI5', encoding='latin-1')

st.sidebar.header("Filters")
segment_filter = st.sidebar.multiselect(
    "Customer Segment",
    options=df['Customer Segment'].unique(),
    default=df['Customer Segment'].unique()
)
market_filter = st.sidebar.multiselect(
    "Market",
    options=df['Market'].unique(),
    default=df['Market'].unique()
)

df = df[(df['Customer Segment'].isin(segment_filter)) & (df['Market'].isin(market_filter))]

st.title("APL Logistics: Customer, Product & Profitability Analysis")
st.write(f"Total Orders: {len(df):,}")
st.write(f"Total Revenue: ${df['Sales'].sum():,.0f}")
st.write(f"Total Profit: ${df['Order Profit Per Order'].sum():,.0f}")

st.header("Revenue & Profit by Delivery Status")

delivery_summary = df.groupby('Delivery Status').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Order Profit Per Order', 'sum')
).reset_index()

st.bar_chart(delivery_summary.set_index('Delivery Status')[['Total_Sales', 'Total_Profit']])

st.header("Category & Product Profitability")

category_summary = df.groupby('Category Name').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Order Profit Per Order', 'sum')
).reset_index()
category_summary['Margin_%'] = (category_summary['Total_Profit'] / category_summary['Total_Sales']) * 100
category_summary = category_summary.sort_values('Total_Profit')

selected_category = st.selectbox("Select a Category to inspect:", category_summary['Category Name'].unique())

filtered = category_summary[category_summary['Category Name'] == selected_category]
st.write(filtered)

st.subheader("All Categories - Sorted by Profit")
st.dataframe(category_summary)

st.header("Customer Value Dashboard")

customer_summary = df.groupby('Customer Id').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Order Profit Per Order', 'sum')
).reset_index().sort_values('Total_Profit', ascending=False)

st.subheader("Top 10 Customers by Profit")
st.dataframe(customer_summary.head(10))

st.subheader("Bottom 10 Customers by Profit")
st.dataframe(customer_summary.tail(10))

st.header("Discount Impact Analyzer")

def get_band(rate):
    if rate < 0.05:
        return '0-5%'
    elif rate < 0.10:
        return '5-10%'
    elif rate < 0.15:
        return '10-15%'
    elif rate < 0.20:
        return '15-20%'
    else:
        return '20-25%'

df['Discount_Band'] = df['Order Item Discount Rate'].apply(get_band)

band_order = ['0-5%', '5-10%', '10-15%', '15-20%', '20-25%']
discount_summary = df.groupby('Discount_Band').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Order Profit Per Order', 'sum')
).reindex(band_order)
discount_summary['Margin_%'] = (discount_summary['Total_Profit'] / discount_summary['Total_Sales']) * 100

st.bar_chart(discount_summary['Margin_%'])

st.subheader("What-If Discount Scenario")
what_if_discount = st.slider("Select a discount rate to simulate (%)", 0, 25, 10)
simulated_margin = 11.75 - ((what_if_discount / 25) * (11.75 - 9.03))
st.write(f"At a {what_if_discount}% discount rate, estimated profit margin: {simulated_margin:.2f}%")
