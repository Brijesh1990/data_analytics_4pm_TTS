# A parent class properties access by its child class and further its happened so on  i.e called multilevel  inheritance 
# A => B => C => D => E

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

class C(B):
    def __init__(self,name,age,address,pincode):
        super().__init__(name,age,address)
        self.pincode=pincode


class D(C):
    def __init__(self,name,age,address,pincode,officeaddress):
        super().__init__(name,age,address,pincode)
        self.officeaddress=officeaddress

# create an object of child class 
obj=D("brijesh",35,"150 feet ring road rajkot",360005,"near panchayat nagar chowk rajkot")
print("Name of users is :",obj.name)
print("Age of users is :",obj.age)
print("Address of users is :",obj.address)
print("Pincode  of users is :",obj.pincode)
print("OfficeAddress  of users is :",obj.officeaddress)
 

