import streamlit as st
import pandas as pd
import numpy as np
import openpyxl
import plotly.express as px

# used excel file and read content
df=pd.read_excel("Sales.xlsx", engine="openpyxl", sheet_name="Sales")
final_revenue=df["Revenue"].sum()
# create dashboard
st.title("Sales Summary App 🚀👤✔")
st.write("Calculate 100% accurate result ✔")
st.metric(
    label="Total Revenue ₹",
    value=f"₹{final_revenue}"   
)