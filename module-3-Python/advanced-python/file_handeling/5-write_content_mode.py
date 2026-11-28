with open("tuple.txt","w") as file:
    if file.mode=="w":
        txt1="tuple is immutable object.\n its is a data types of python used in data structures in python.\n"
        txt2="tuple are defined by () bracket"
        
        print(file.write(txt1))
        print(file.write(txt2))