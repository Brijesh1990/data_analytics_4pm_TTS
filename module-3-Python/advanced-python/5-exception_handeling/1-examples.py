number=10
try:
    result=number/0
except ZeroDivisionError:
    print("Can not divide by zero")
else:
    print(result)
finally:
    print("Execution completed")