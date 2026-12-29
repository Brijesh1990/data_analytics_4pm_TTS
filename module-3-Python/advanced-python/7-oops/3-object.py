# object is an instances of class or examples of class 
# object is defined as class name A()
# object is an entity that can defined as name of class 
# class and object is co-related with each other
# A class is nothing when ever we can not create its object 


class ABC:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
# create an object 
obj=ABC("kalpit",22)  # here ABC() is an object of class ABC
print("My name is :",obj.name)
print("I am  :",obj.age,"Years of Old")
