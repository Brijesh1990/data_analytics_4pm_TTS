# dictionary is a part of data structures 
# dict is stored data in {key:value}
# dict is defined as constructor 
# dict is also defined as dict()
# dict is stored any type of data i.e int | boolean | string | list etc
# dict is a mutable (can be changed)
# dict stored dublicate data
# access data types of dict used type() method 

# employee={
#     id:1,
#     "name":"brijesh",
#     "age":35,
#     "edu":"IT",
#     "salary":115420
    
# }  

# print(employee)
# print(type(employee))
# print(employee["name"])
# print(employee["age"])
# print(employee["salary"])


# iterate a dictionary 
# for i in employee:
#     print(i)
#     print(type(i))

# iterate a dictionary with values
# for i in employee.values():
#     print(i)
#     print(type(i))


# iterate  dict with key:values

# for i in employee.items():
#     print(i)
#     print(type(i))

# for i in employee.keys():
#     print(i)
#     print(type(i))


# employee={
#     id:1,
#     "name":"brijesh",
#     "age":35,
#     "edu":"IT",
#     "salary":115420
    
# }  

# res=employee.clear()
# print(res)

# print(employee.update({"name":"dhruv"}))

# res=employee.update({"name":"dhruv"})
# print(type(res))
# print(employee)

# res=employee.update({"name":"dhruv"})
# print(res)
# print(employee)


# res=employee["country"]="india"
# print(res)
# print(employee)

# res=employee.clear()
# print(res)
# print(employee)

# res=employee.pop("name")
# print(res)
# print(employee)


# employees={
  
#   id:[1,2,3,4,5,6,7],
#   "name":["raj","kumar","sneh","dhruv","kalpit","bhavika","rutwick"],
#   "age":[19,22,24,25,21,18,23]
    
# } 

# print(employees)
# print(type(employees))
# print(employees["name"])
# print(employees["age"])

# print(employees["name"])
# print(employees["name"][3])
# print(employees["name"][6])
# print(employees[1:0])

# for i in employees:
#     print(i)
    
# for i in employees.values():
#     print(i)

# for i in employees.items():
#     print(i)


# for i in employees.keys():
#     print(i)
    
# after iterate check data types of values stored in dict is list
# for i in employees.values():
#     print(i)
#     print(type(i))
    
    
# dictionary defined as constructor 
emp=dict({
    id:1001,
    "name":"brijesh",
    "age":35,
    "salary":124500,
    "edu":"IT"
})
print(emp)
print(type(emp))