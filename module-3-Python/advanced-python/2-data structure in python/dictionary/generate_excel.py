# generate excel
with open("employees_data.xlsx","w") as f:
    if f.mode=="w":
        print("file generated")
    else:
        print("something went wrong")