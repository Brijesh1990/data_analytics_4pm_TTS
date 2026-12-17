# A parent class properties  access by its  child class and also access so on  i.e called multilevel inheritance

# examples 
#   A => B => C => D => E => F


class employee: 
    def __init__(self,name,age):
        self.name=name 
        self.age=age 
class hr(employee):
    def __init__(self, name, age, hrname):
        super().__init__(name, age)
        self.hrname=hrname
class company(hr):
    def __init__(self, name, age, hrname,companyname):
        super().__init__(name, age, hrname)
        self.companyname=companyname
        
# create an object of class company 
obj=company("bhavika","24","Ms Ritu patel","Tops technologies pvt ltd")
print("Name of employees is :",obj.name) 
print("Age of employees is :",obj.age)
print("Name of HR is  is :",obj.hrname)
print("Name of Company is  :",obj.companyname)         
