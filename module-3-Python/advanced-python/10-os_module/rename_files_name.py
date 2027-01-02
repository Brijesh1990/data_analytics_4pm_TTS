import os 
path="tuple.txt"

try:
    os.rename(path,"list_examples_data.txt")
    print("file renamed successfully")
except FileNotFoundError:
    print("file not found")
except PermissionError:
    print("denied persmission")