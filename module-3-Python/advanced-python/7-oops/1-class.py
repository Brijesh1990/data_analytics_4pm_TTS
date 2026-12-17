# A class is a group of member and its member function i.e called class
# A class is a blueprint of any object i.e called class
# A class is nothing whenever we can not create its object 

# syntax
# class className:
    # class body
    # member function  
# call object 

# class A:
#     def __init__(self,name):
#         self.name=name
# #create an object of class
# obj=A("brijesh")
# print(obj.name)

class A:
    def __init__(self,name, address, mobile, department):
        self.name=name
        self.address=address 
        self.mobile=mobile 
        self.department=department 
                        
#create an object of class
obj=A("brijesh","150 feet ring road rajkot","9998003879","IT")
print("Your name is :",obj.name)
print("Your address is :",obj.address)
print("Your Mobile is :",obj.mobile)
print("Your Department is :",obj.department)

 
        
    
    
 