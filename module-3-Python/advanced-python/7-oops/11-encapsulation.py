# encapsulation is a feature of oops 
# encapsulation is used to wrap up a data in single object i.e also called encapsulation
# data access in encapsulation by access modifier or access specifier 

# private  
# public 
# protected 
# encapsulation is used for visibility of data by using private | public | protected 

# public : access any class property inside or outside anywhere i.e called public 
# protected : access a class properties by its one child class i.e called protected 
# private :access  data inside of class only i.e called private 


#examples 

# public 
# class employee:
#     def __init__(self,name):
#         self.name=name #accessible via public 
#         # create a public method 
#     def display_name(self):
#         print(self.name)
# obj=employee("brijesh")
# obj.display_name() #accessible via public 
# print(obj.name) ##accessible anywhere 
         
# private : accessible only inside of class 

# class employee:
#     def __init__(self,name):
#         # public attributes 
#         self.name=name
#     # public method 
#     def show_age(self,age):
#         print(age)
#     # private method 
#     def show_address(self):
#         print("Your address is :",self.__address)
        
# # create an object 
# obj=employee("brijesh")
# print(obj.name) # accessible name via public 
# obj.show_age(35) # accessible age via public 
# obj.show_address("150 feet ring road rajkot") #not accessible outside of class because it is private


# protected : access parent class properties  by one child class only i.e called protected 
   
class employee:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class subemployee(employee):
    def show_age(self):
        print("Employee name is :",self.name)
        print("Employee age is :",self.age)
obj=subemployee("brijesh kumar pandey",35)
obj.show_age()
# accessible because of this is a protected
 
