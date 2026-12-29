#  A constructor is same name of class 
#  A constructor is called automatically when class object created 
#  A constructor is called via its attributes 
#  A constructor is same name of class when we create an object of class constructor automatically called 
# A constructor initialized as __init__() in python


# simple this is an constructor 

# class ABC:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
        
# # create an object 
# obj=ABC("kalpit",22)
# print("My name is :",obj.name)
# print("I am  :",obj.age,"Years of Old")
    

# constructor defined as its attributes 
class ABC:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(self.name)
        print(self.age)    
        
# create an object 
obj=ABC("kalpit",22)
obj.display()        
