# A class is a blue print of an object 
# A class is nothing whenever we can not create its object 
# A class is group of member and its member function i.e called class 

# syntax 

# class className:
#     member function:
#         statements 
# create an object 
# call member function 


# simple examples of class
# class A:
#     def display(name,age):
#         res=f"My firstName is :{name} \n My age is : {age}"
#         print(res)
# # call an object 
# obj=A()
# A.display("Brijesh",35)



# simple examples of class with constructor 

class ABC:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
# create an object 
obj=ABC("kalpit",22)
print("My name is :",obj.name)
print("I am  :",obj.age,"Years of Old")
        