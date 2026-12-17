# inheritance is an features of oops 
# inheritance means A parent class properties access by its child class i.e called inheritance 
#  A => B

# types of inheritance 
# 1. single inheritance
# 2. multilevel inheritance
# 3. multiple inheritance



# syntax 

# class className1:
#     # member function 
#     # body of class
# class className2(className1):
#     # member function 
#     # body of class
# # object create here 
# obj=className2()


class A: 
    def __init__(self,name,age):
        self.name=name 
        self.age=age 
class B(A):
    def __init__(self, name, age, address):
        super().__init__(name, age)
        self.address=address
# create an object of class B 
obj=B("bhavika","24","50 feet ring road rajkot")
print("Name of users is :",obj.name) 
print("Age of users is :",obj.age)
print("Address of users is :",obj.address)         