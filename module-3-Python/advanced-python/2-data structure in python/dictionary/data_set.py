import matplotlib.pyplot as plt
import pandas as pd
# python dataframes pandas 
data={
    
    "name":["bhavika","kalpit","dhruv","rajesh","kumar","smit"],
    "age":[24,25,26,23,24,25],
    "salary":[24500,25500,26500,26500,28500,29800]
    
} 
print("================dictionary================")
print(data)
print(type(data))
print("================dataFrame================")
# create a dataframes 
df=pd.DataFrame(data)
print(df)
# applied all statistics expression
print("======================max salary========================")
print("Max salary is :",df["salary"].max())
print("======================min salary========================")
print("Min salary is :",df["salary"].min())
print("======================sum salary========================")
print("Total sum salary is :",df["salary"].sum())
print("======================average salary========================")
print("Average salary is :",df["salary"].mean())