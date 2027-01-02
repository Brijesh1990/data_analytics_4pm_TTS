# w.a.p to find odd even numbers using lambda
# check=lambda x:"Even" if x%2==0 else "odd"
# print(check(10))
# print(check(13))

# odd even but take input from users 
x=int(input("Enter a Numbers :"))
check=lambda x:"Even" if x%2==0 else "odd"
# print(check(x))
print("The Numbers is :",check(x))
