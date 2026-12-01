file=open("employee_data.xlsx", "w")
if file.mode == 'w':
        file.write("Employee ID  Employee Name  Employee Salary\n")
        file.write("1  kalpit  50000\n")
        file.write("2  bhavika  60000\n")
        file.write("3  dhruv  70000\n")
        print("Data written to the file successfully.")
file.close()