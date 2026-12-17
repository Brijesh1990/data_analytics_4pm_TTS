# An object is a instances of class 
# An object is an examples of class 
# An object is always call same name of class
# An object is always create of a class 

# syntax 

# class className:
    # member function
    # class body 
# call a object of class
# obj=A() here A() is an object of class A


class Animal:
    def __init__(self, petname, spicies):
        self.petname=petname 
        self.spicies=spicies
# create an object 
obj=Animal("Tiger","Bull Dog") # Animal() is an object of class Animal
print("Name of Dog is :",obj.petname)
print("The breed of Dogs is  :",obj.spicies)
        