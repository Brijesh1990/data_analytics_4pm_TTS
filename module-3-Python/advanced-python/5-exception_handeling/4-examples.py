email='dhruv@gmail.com'
pwd='123456'
try:
    em=input("Enter your email :")
    pas=input("Enter your Password :")
    if email==em and pwd==pas:
        print('Logged in successfully')
    else:
        print('Email and password are wrong')
except ValueError:
    print("Something went wrong")
finally:
    print('Execution completed')
    
    