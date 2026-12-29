# A multiple parent class properties access by one chile class i.e called multiple inheritance
# Python support multiple inheritance 

class A:
    def __init__(self,name):
        self.name=name
class B:
    def __init__(self,age):
        self.age=age
class C:
    def __init__(self,pincode):
        self.pincode=pincode
        
class D(A,B,C):
    def __init__(self, name, age, pincode):
        A.__init__(self,name)
        B.__init__(self,age)
        C.__init__(self,pincode)
    def display(self):
        print("Name is :",self.name)
        print("Age  is :",self.age)
        print("Pincode  is :",self.pincode)
# create an object 
obj=D("brijesh",35,360001)
obj.display()