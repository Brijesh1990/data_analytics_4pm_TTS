import os 
path="list.txt"

try:
    os.rename(path,"tuple_examples_data.txt")
    print("file renamed successfully")
except FileNotFoundError:
    print("file not found")
except PermissionError:
    print("denied persmission")