# try:
#     result="100"/2
# except ArithmeticError:
#     print("Can not divide Airthmatical Error")
# else:
#     print(result)
# finally:
#     print("Execution completed")


try:
    result=int("100")/2
except ArithmeticError:
    print("Can not divide Airthmatical Error")
else:
    print(result)
finally:
    print("Execution completed")