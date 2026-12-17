import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Business Performance Dashboard", page_icon="📊", layout="wide")
st.title("Business Performance Dashboard")
st.caption("Sample dataset for demonstration • Replace with your own sales data before business use")
df = pd.read_csv("data/sample_sales_data.csv", parse_dates=["Order_Date"])
with st.sidebar:
    st.header("Dashboard navigation")
    page = st.radio("Go to", ["Overview", "Products & Regions", "Data"])
    st.divider()
    min_d, max_d = df.Order_Date.min().date(), df.Order_Date.max().date()
    date_range = st.date_input("Order date range", (min_d, max_d), min_value=min_d, max_value=max_d)
    region = st.multiselect("Region", sorted(df.Region.unique()), default=sorted(df.Region.unique()))
    category = st.multiselect("Category", sorted(df.Category.unique()), default=sorted(df.Category.unique()))
if isinstance(date_range, tuple) and len(date_range)==2:
    d1,d2=date_range
else:
    d1,d2=min_d,max_d
f=df[(df.Order_Date.dt.date>=d1)&(df.Order_Date.dt.date<=d2)&df.Region.isin(region)&df.Category.isin(category)]
sales=f.Sales.sum(); profit=f.Profit.sum(); orders=f.Order_ID.nunique()
margin=profit/sales*100 if sales else 0
prev_start=pd.Timestamp(d1)- (pd.Timestamp(d2)-pd.Timestamp(d1))-pd.Timedelta(days=1)
prev_end=pd.Timestamp(d1)-pd.Timedelta(days=1)
prev=df[(df.Order_Date.dt.date>=prev_start.date())&(df.Order_Date.dt.date<=prev_end.date())&df.Region.isin(region)&df.Category.isin(category)].Sales.sum()
growth=((sales-prev)/prev*100) if prev else 0
if page=="Overview":
    a,b,c,d=st.columns(4)
    a.metric("Total sales",f"${sales:,.0f}")
    b.metric("Total profit",f"${profit:,.0f}")
    c.metric("Orders",f"{orders:,}")
    d.metric("Profit margin",f"{margin:.1f}%")
    st.metric("Sales growth vs previous equal-length period",f"{growth:+.1f}%")
    monthly=f.set_index("Order_Date").resample("MS")[["Sales","Profit"]].sum().reset_index()
    st.subheader("Sales and profit over time")
    st.plotly_chart(px.line(monthly,x="Order_Date",y=["Sales","Profit"],markers=True,title="Monthly sales and profit"),use_container_width=True)
    left,right=st.columns(2)
    left.plotly_chart(px.bar(f.groupby("Category",as_index=False).Sales.sum(),x="Category",y="Sales",title="Sales by category"),use_container_width=True)
    right.plotly_chart(px.pie(f,values="Sales",names="Region",title="Sales mix by region"),use_container_width=True)
elif page=="Products & Regions":
    left,right=st.columns(2)
    left.plotly_chart(px.bar(f.groupby("Product",as_index=False).Profit.sum().sort_values("Profit",ascending=False),x="Product",y="Profit",title="Profit by product"),use_container_width=True)
    right.plotly_chart(px.bar(f.groupby("Region",as_index=False).Sales.sum(),x="Region",y="Sales",title="Sales by region"),use_container_width=True)
    st.subheader("Category and region detail")
    st.dataframe(f.groupby(["Region","Category"],as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum"),Orders=("Order_ID","nunique")),use_container_width=True)
else:
    st.subheader("Filtered transaction data")
    st.dataframe(f, use_container_width=True)
    st.download_button("Download filtered CSV",f.to_csv(index=False),"filtered_sales.csv","text/csv")
