with open("read_me.txt", "r") as file:
    # content = file.read()
    # print("Content of the file:", content)
    
    content = file.read(50)
    print("Content of the file:", content)
    
    