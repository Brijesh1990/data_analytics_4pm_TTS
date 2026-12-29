# A parent class properties access by its one child class i.e called single inheritance 
# A => B
# here A is parent class 
# here B is child class 

class A:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class B(A):
    def __init__(self,name,age,address):
        super().__init__(name,age)
        self.address=address

# create an object of child class 
obj=B("brijesh",35,"150 feet ring road rajkot")
print("Name of users is :",obj.name)
print("Age of users is :",obj.age)
print("Address of users is :",obj.address)
 

