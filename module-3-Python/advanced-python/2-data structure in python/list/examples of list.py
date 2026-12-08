# stored in [] 
# stored any data types 
# stored with index
# work as an array 
# defined as constructor 
# list["brijesh","rajesh"]

# list=["brijesh","rajesh","kumar","lokesh","rani"]
# print(list)
# print(type(list))
# print(list[0]) 
# print(list[1])
# # slicing
# print(list[0:1])
# print(list[1:0])
# print(list[0:-1])
# print(list[0:-2])   

# # reversed
# print(list[::-1])  

# list stored inside of dictionary
# data={
    
#     "name":["brijesh","kumar","lokesh","rajesh"],
#     "age":[35,24,31,32],
#     "salary":[115000,24000,31000,32000]
# }

# print(data)
# print(data["name"])
# print(data["age"])
# print(data["salary"])

# if we iterate 
# for i in data:
#     print(i) 

# for i in data.values():
#     print(i)


# find all statistics calculations 
# print("===================sum of salary=================")
# print("sum of salary :",sum(data["salary"]))
# print("===================max of salary=================")
# print("max of salary :",max(data["salary"]))
# print("===================min of salary=================")
# print("min of salary :",min(data["salary"]))


# import pandas as pd 
# data={
    
#     "name":["brijesh","kumar","lokesh","rajesh"],
#     "age":[35,24,31,32],
#     "salary":[115000,24000,31000,32000]
# } 

# create a tabular layout
# df=pd.DataFrame(data)
# print(df)
# # applied all statistical expression 
# print("sum of salary :",df["salary"].sum())
# print("avg of salary :",df["salary"].mean())
# print("max of salary :",df["salary"].max())
# print("min of salary :",df["salary"].min())



# list is mutable can be change on run times using its method

numbers = [0, 1, 2, 3, 4, 5, 6, 7]

print(numbers[1:5])    # [1, 2, 3, 4]
print(numbers[:4])     # [0, 1, 2, 3]
print(numbers[4:])     # [4, 5, 6, 7]
print(numbers[::2])    # [0, 2, 4, 6]
print(numbers[1::2])   # [1, 3, 5, 7]
print(numbers[::-1])   # [7, 6, 5, 4, 3, 2, 1, 0]
print(numbers[-3:])    # [5, 6, 7]


## 5. Adding Items

### append(): add to the end

fruits = ["apple", "banana"]
fruits.append("mango")

print(fruits)  # ['apple', 'banana', 'mango']


### insert(): add at a position

fruits = ["apple", "mango"]
fruits.insert(1, "banana")

print(fruits)  # ['apple', 'banana', 'mango']


### extend(): add all items from an iterable

numbers = [1, 2]
numbers.extend([3, 4])
numbers.extend(range(5, 7))

print(numbers)  # [1, 2, 3, 4, 5, 6]

### `append()` vs `extend()`


list1 = [1, 2]
list1.append([3, 4])
print(list1)  # [1, 2, [3, 4]]

list2 = [1, 2]
list2.extend([3, 4])
print(list2)  # [1, 2, 3, 4]


## 6. Removing Items

### remove(): remove the first matching value

fruits = ["apple", "banana", "mango", "banana"]
fruits.remove("banana")

print(fruits)  # ['apple', 'mango', 'banana']



### pop(): remove and return an item

fruits = ["apple", "banana", "mango"]

last = fruits.pop()
print(last)     # mango
print(fruits)   # ['apple', 'banana']

first = fruits.pop(0)
print(first)    # apple
print(fruits)   # ['banana']




### del: delete an item or slice

numbers = [10, 20, 30, 40, 50]

del numbers[1]
print(numbers)  # [10, 30, 40, 50]

del numbers[1:3]
print(numbers)  # [10, 50]


### clear(): remove every item

numbers = [1, 2, 3]
numbers.clear()

print(numbers)  # []
