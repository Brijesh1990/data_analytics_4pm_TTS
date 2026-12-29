import streamlit as st
import pandas as pd
import numpy as np
import openpyxl
import plotly.express as px

# used excel file and read content
df=pd.read_excel("Sales.xlsx", engine="openpyxl", sheet_name="Sales")
final_revenue=df["Revenue"].sum()
# create dashboard
st.success("Dashboard Generated successfully")
st.title("Sales Summary App 🚀👤✔")
st.write("Calculate 100% accurate result ✔")
# create a cards 
col1, col2, col3, col4=st.columns(4)
with col1:
    st.metric(
        label="Total Product",
        value=f"{df["Product"].count()}"
    )
    
with col2:
    st.metric(
        label="Max Sale",
        value=f"{df["Revenue"].max()}"
    )
    
with col3:
    st.metric(
        label="Average Sale",
        value=f"{df["Revenue"].mean()}"
    )
    
with col4:
    st.metric(
        label="Total Revenue ₹",
        value=f"{df["Revenue"].sum()}"
    )
# final revenue 
st.metric(
    label="Total Revenue ₹",
    value=f"₹{final_revenue}"   
)
# divider
st.divider()
st.header("Display Excel in tabular Layout")
st.table(df)    
# display chart
show_chart=px.pie(
    df,
    names="Product",
    values=f"{"Revenue"}",
    title="Products wise Sale revenue",
    hole=0.4
)
st.plotly_chart(show_chart,width="content")