# what is lambda function in python ?
1. A lambda function in python is a small anonymous function is defined using lamda keyword 
2. its is used when you need a function for a short operation without defining it using the traditional **def** keyword

# Normal vs Lambda function 

```
def add(a,b):
   return a+b

result=add(10,20)
print(result) 

```

```
add=lambda a, b: a+b
print(add(10,20))

```

# syntax of lambda function 

**syntax**

```
lambda argument: expression

lambda : keyword
argument : parameter or input parameter
expression : single expression that returns a result

```