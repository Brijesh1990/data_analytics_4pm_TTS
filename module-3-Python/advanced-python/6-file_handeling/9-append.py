file=open("list_examples_data.txt", "a")
if file.mode == 'a':
    file.write("\nThis is a new line added to the file.")

file.close()