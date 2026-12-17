import pandas as pd 
import matplotlib.pyplot as plt
import statistics as st 
import seaborn as snb
import openpyxl
# read a excel file 
df=pd.read_excel("expens.xlsx", engine="openpyxl", sheet_name="expens")
print(df)

# all statistics calculations 
amount=df["Amount"]
print("Excels amount :",amount)
# all statistical expression 
print("Mean of expense :",st.mean(amount))
print("Median of expense :",st.median(amount))
print("Mode of expense :",st.mode(amount))
print("Maximum of expense :",max(amount))
print("Minimum of expense :",min(amount))
print("Variance of expense :",st.variance(amount))
print("Standard derivation of expense :",st.stdev(amount))

# categories wise summary
print("============categories wise expenses====================")
summary=df.groupby("Category")["Amount"].sum()
print("Category wise expenses :",summary)

# create a to visualized excel data
# bar chart
# summary.plot(kind="bar", title="Categories wise Expenses")
# plt.xlabel("Category")
# plt.ylabel("Total Amount")
# plt.show()

# pie chart 
summary.plot(kind="pie",autopct="%1.1f%%")
plt.title("Categories wise expenses")
plt.ylabel("")
plt.show()
