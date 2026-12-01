with open("list_examples_data.txt", "a+") as file:
    if file.mode == 'a+':
        file.write("\n Another This is a new line added to the file.")
        file.seek(0)  # Move the cursor to the beginning of the file
        content = file.read()  # Read the entire content of the file
        print("Content of the file after appending:",content)