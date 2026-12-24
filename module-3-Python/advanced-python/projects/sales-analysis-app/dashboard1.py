# used streamlit create dashboard GUI app
import streamlit as st 
import pandas as pd 
import statistics
import plotly.express as px
# create a dataset 
data={
    "name":["bhavika","dhruv","kalpit","smith","bahvesh","sukesh"],
    "qty":[25,35,5,15,9,12],
    "price":[2500,35500,15500,8500,12800,14850],
    "added_date":["12-12-2026","09-12-2026","03-12-2026","01-12-2026","05-12-2026","19-12-2026"]
    
}
df=pd.DataFrame(data)
print(df)
# create to find max sale
# final revenue
result=df['price'].sum()
print(result)
print("Max sale price is : ",df["price"].max())
print("Min sale price is : ",df["price"].min())
print("Total sum of  sale price is : ",df["price"].sum())
print("Average sale price is : ",df["price"].mean())
print("Median sale price is : ",statistics.median(df["price"]))
print("Mode sale price is : ",statistics.mode(df["price"]))
print("Statndard deviation sale price is : ",statistics.stdev(df["price"]))
# create a web apps dashboard 
st.title("Angel One Analysis App 🚀😍🚀")
st.write("Best App that provides 100 Percentage exact result 👤")
st.success("✔ Angel One App created successfully !!!!!")
# add KPI cards 
col1, col2, col3, col4=st.columns(4)
with col1:
    st.metric(
        label="Sum of Salary",
        value=f"{result}"
    )
with col2:
    st.metric(
        label="Max  Salary",
        value=f"{df["price"].max()}"
    )
with col3:
    st.metric(
        label="Average  Salary",
        value=f"{df["price"].mean()}"
    )
with col4:
    st.metric(
        label="Total Users",
        value=f"{df["name"].count()}"
    )

st.header("Angel One App 😍")
st.metric(
    label="Total Revenue in ₹",
    value=f"₹ {result}",
    delta="10%"
)
# total revenue and all calculations 
# display in app 
st.divider()
st.header("Final statistics Calculations 📃")
st.subheader("Final Businness Report ✅!!!")
st.write(f"**Total Revenue :** ₹{df["price"].sum()}")
st.write(f"**Total Average of Revenue :** ₹{df["price"].mean()}")
st.write(f"**Total Users :** {df["name"].count()}")

# add divider
st.divider()
st.header("Tabular Layout 📃")
st.table(df)
# visualized data
st.divider()
st.header("Visualised Data 📃")
view_chart=px.pie(
    df,
    names="name",
    values="price",
    hole=0.4,
    title="Salary wised Data visualized"
)

st.plotly_chart(view_chart, width="content")
