# A constructor is same name of class 
# if we create an object of class constructor automatically called 
# constructor automatically called when create it object 
# here a def __init__(self): defined as constructor of class A 
class A:
    def __init__(self, fullName, Mobile):
        self.fullName=fullName
        self.Mobile=Mobile
# object create 

obj=A("Brijesh Kumar pandey","9998003879")
print("FullName is :",obj.fullName)
print("Mobile is :",obj.Mobile)

         
 