# define a file  
file=open("dictionary.txt","w")
if file:
    print("file successfully opened")
else:
    print("file not opened successfully")

file.close()
