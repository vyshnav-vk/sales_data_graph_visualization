import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------
# PAGE CONFIG
# -------------------
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------------------
# LOAD DATA
# -------------------
@st.cache_data
def load_data():
    df = pd.read_csv("sales_data_sample.csv", encoding='latin1')
    df['ORDERDATE'] = pd.to_datetime(df['ORDERDATE'])
    return df

df = load_data()

# -------------------
# SIDEBAR FILTERS
# -------------------
st.sidebar.header("Filters")

year = st.sidebar.multiselect(
    "Select Year",
    options=df["YEAR_ID"].unique(),
    default=df["YEAR_ID"].unique()
)

country = st.sidebar.multiselect(
    "Select Country",
    options=df["COUNTRY"].unique(),
    default=df["COUNTRY"].unique()
)

product = st.sidebar.multiselect(
    "Select Product Line",
    options=df["PRODUCTLINE"].unique(),
    default=df["PRODUCTLINE"].unique()
)

filtered_df = df[
    (df["YEAR_ID"].isin(year)) &
    (df["COUNTRY"].isin(country)) &
    (df["PRODUCTLINE"].isin(product))
]

# -------------------
# HEADER
# -------------------
st.title("📊 Sales Visualization Dashboard")
st.markdown("Interactive dashboard using Streamlit")

# -------------------
# KPI METRICS
# -------------------
total_sales = filtered_df["SALES"].sum()
total_orders = filtered_df["ORDERNUMBER"].nunique()
avg_sales = filtered_df["SALES"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Orders", total_orders)
col3.metric("Average Sale", f"${avg_sales:,.2f}")

# -------------------
# SALES TREND
# -------------------
st.subheader("Sales Trend Over Time")

sales_trend = filtered_df.groupby("ORDERDATE")["SALES"].sum().reset_index()

fig1 = px.line(
    sales_trend,
    x="ORDERDATE",
    y="SALES",
    title="Sales Over Time"
)

st.plotly_chart(fig1, use_container_width=True)

# -------------------
# SALES BY COUNTRY
# -------------------
col4, col5 = st.columns(2)

with col4:
    st.subheader("Sales by Country")

    country_sales = filtered_df.groupby("COUNTRY")["SALES"].sum().reset_index()

    fig2 = px.bar(
        country_sales,
        x="COUNTRY",
        y="SALES"
    )

    st.plotly_chart(fig2, use_container_width=True)

with col5:
    st.subheader("Deal Size Distribution")

    fig3 = px.pie(
        filtered_df,
        names="DEALSIZE"
    )

    st.plotly_chart(fig3, use_container_width=True)

# -------------------
# PRODUCT PERFORMANCE
# -------------------
st.subheader("Product Line Performance")

product_sales = filtered_df.groupby("PRODUCTLINE")["SALES"].sum().reset_index()

fig4 = px.bar(
    product_sales,
    x="PRODUCTLINE",
    y="SALES",
    color="PRODUCTLINE"
)

st.plotly_chart(fig4, use_container_width=True)

# -------------------
# SCATTER PLOT
# -------------------
st.subheader("Quantity vs Sales")

fig5 = px.scatter(
    filtered_df,
    x="QUANTITYORDERED",
    y="SALES",
    color="PRODUCTLINE",
    hover_data=["CUSTOMERNAME"]
)

st.plotly_chart(fig5, use_container_width=True)

# -------------------
# DATA TABLE
# -------------------
st.subheader("Raw Data")

st.dataframe(filtered_df)