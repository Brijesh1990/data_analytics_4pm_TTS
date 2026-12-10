# set is an data types of python
# set provides a mutable object(can be add | update | remove ) data on run time
# set dont stored data on its index because of its index in not fixed 
# set can be stored duplicate data and replace duplicate value 
# set in stored data in unordered index 
# set is used to stored data {} but can not in key:value paired 
# set also will be create via its constructor set({})
# set dont hav an positions to stored data 
# set is in unordered 


# examples 

# set as constructor
# emp=set({})
# print(emp)
# print(type(emp))

# blank set 
# emp={"rajesh"}
# print(emp)
# print(type(emp))

# emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
# print(emp)
# print(type(emp))

# set can be stored any type of data 
# emp={"dhruv",25,"IT",3.125,True}
# print(emp)
# print(type(emp))
# # iterate the set 
# for i in emp:
#     print(i)
#     print(type(i))


# set will be defined or assign any variable after defined the set

# emp={"rajesh",35,"IT"}
# name,age,dep=emp 
# print(name)
# print(age)
# print(type(dep))

# slicing of set  : can not support slicing 

# emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
# print(emp)
# print("=============slice the bhavika=================")
# print(emp[0:-1]) #error
# print("=================reverse the set===============")
# print(emp[::-1])


# stored every type data 
# emp={("rajesh","puneet","dhruv","kalpit","bhavika")}
# print(emp)
# print("=============slice the bhavika=================")
# print(emp[0:-1]) #error
# print("=================reverse the set===============")
# print(emp[::-1])

# set removed dublicate data 
# number={1,2,2,3,3,3,4,5,5}
# print(number)
# print(type(number))

# set is mutable add | update | remove | pop | clear set 

# add data in set
# emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
# emp.add('kuldeep')
# print(emp)

# update set
# emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
# emp.update(["rajesh","kumar"])
# print(emp)

# removed 
# emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
# emp.remove("rajesh")
# print(emp)

# pop 
# emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
# emp.pop()
# print(emp)

# emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
# emp.pop()
# print(emp)


# emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
# emp.clear()
# print(emp)
# print(type(emp))
 
 
# emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
# res=emp.pop()
# print(res)
# print(emp)  

emp={"rajesh","puneet","dhruv","kalpit","bhavika"}
res=emp.pop()
print(res)
print(emp)  
# iterate 

for i in emp:
    print(i)