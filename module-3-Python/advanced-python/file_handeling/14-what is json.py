# what is json ? 
# json stands for javascript object notations
# json data are used to fetch api in formate of .json
# json stored data in object 
# json used import json inbuilt module

import json
employee={
    "id":101,
    "name":"brijesh",
    "age":35,
    "departments":"IT",
    "skills":["python","DA","Data science","Machine Learning","SQL","MYsql","PowerBI"]
}

with open("employee_api.json","w") as file:
    res=json.dump(employee, file, indent=4)
    print(res)
   

print(employee["name"])
print(employee["age"])
print(employee["skills"])
 