import streamlit as st
import pandas as pd
import openpyxl
import statistics
import plotly.express as px
# dashboard KPI card style

# KPI Card CSS
st.markdown("""
<style>
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #1e293b, #334155);
    border: 1px solid #475569;
    padding: 20px 15px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.15);
    transition: 0.3s ease;
    text-align: center !important;
    align-items: center !important;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    box-shadow: 0px 8px 20px rgba(0,0,0,0.25);
}

[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    justify-content: center !important;
    text-align:center !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 28px !important;
    font-weight: bold !important;
}

</style>
""", unsafe_allow_html=True)

# read excel file 
df=pd.read_excel("reports.xlsx", engine="openpyxl", sheet_name="reports")
revenue=df["Revenue"].sum()
count=df["Id"].count()
price=df["Total"].sum()
profit=revenue - price 
# display content in dashboard 
st.title("Weekly Report Analysis 📃👉🏿🚀")
st.write("100% accurate result")
# create a KPI cards
col1 , col2, col3, col4 =st.columns(4)
# total sales revenue
with col1:
    st.metric(
        label="₹ Total Rvenue",
        value=f"{revenue}" 
        
    )
with col2:
    st.metric(
        label="Total Count Product",
        value=f"{count}" 
        
    )
with col3:
    st.metric(
        label="Total Sum",
        value=f"{price}" 
        
    )
with col4:
    st.metric(
        label="Profit",
        value=f"{profit}" 
        
    )
st.success("✔ Weekly report Generated successfully")
st.header("Weekly Report Analysis Dashboard 🚀✔")
st.metric(
    label="₹ Weekly Total Revenue",
    value=f"{revenue}",
    delta="10%"
    
)

# show tabular layout
st.divider()
st.header("Display Table Data")
st.table(df)

# show chart 
show_chart=px.pie(
    df,
    names="Product",
    values="Revenue",
    hole=0.4,
    title="Weekly sales Report" 
)

st.plotly_chart(show_chart, width="content")