# abstraction is an features of oops 
# abstraction is used for data hiding process
# abstract class is hide some internal data user can see external data 
# abstract is used for hiding data 
# abstract class we never create its object 
# we can access abstract class properties by using inheritance 

# examples 

from abc import ABC, abstractclassmethod
class Greet:
    @abstractclassmethod
    def say_hello1(self):
        return 'i am Brijesh kumar pandey'


class English(Greet):
    def say_hello2(self):
        return 'hi i am fine'

# create an object 
obj=English()
print(obj.say_hello1())
print(obj.say_hello2())
