# A parent class properties only access by its one child class i.e called single inheritance

# examples 
#   A => B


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
