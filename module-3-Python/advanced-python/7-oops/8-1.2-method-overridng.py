# method overriding is performed any operation or task using same function pass with same arguments that called method overriding

# examples 

class display1:
    def info(self,a,b):
        print(a)
        print(b)
class display2(display1):
    def info(self,a,b,c,d):
        print(a)
        print(b)
        print(c)
        print(d)
        # performed operations 
        a+=b 
        print("Additions of numbers is :",a)
        # a=30
        # performed multiplication 
        a*=b 
        print("Multiplication is :",a)
# create an object 
obj=display2()
obj.info(10,20,30,40)
