# w.a.p to add two numbers take input from users in oops structures 
class Addition:
    def __init__(self,a,b):
        self.a=a 
        self.b=b
        self.c=a+b
    def display(self):
        print("Additions of numbers is :",self.c)
a=int(input("Enter a values :"))
b=int(input("Enter b values :"))
obj=Addition(a,b)
obj.display()
                
        