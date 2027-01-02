# sort a students according to his marks 
students=[
    ("jay",80),
    ("kalpit",95),
    ("bhavika",79),
    ("dhruv",82)
]

res=sorted(students, key=lambda x:x[1])
print(res)