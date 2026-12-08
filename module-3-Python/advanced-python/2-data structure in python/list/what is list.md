# What is a List in Python?

A **list** is an ordered, changeable (mutable) collection of items. It is written with square brackets `[]` and can store values of one or many data types.

```python
numbers = [10, 20, 30, 40]
names = ["Anil", "Sunita", "Ravi"]
mixed = [10, "Python", 3.14, True, None]
empty = []
nested = [[1, 2], [3, 4]]
```

The main properties of a Python list are:

- Ordered: items keep their insertion order.
- Mutable: items can be added, changed, or removed.
- Heterogeneous: one list can contain different types.
- Indexed: each item has a numeric position.
- Allows duplicates.
- Dynamic: its size can change at runtime.

---

## 1. Creating Lists

### Empty list

```python
numbers = []
numbers = list()

print(numbers)  # []
```

### List with initial values

```python
fruits = ["apple", "banana", "mango"]
print(fruits)
```

Output:

```text
['apple', 'banana', 'mango']
```

### List from another iterable

```python
characters = list("Python")
numbers = list(range(1, 6))

print(characters)  # ['P', 'y', 't', 'h', 'o', 'n']
print(numbers)     # [1, 2, 3, 4, 5]
```

### Repeating values

```python
zeros = [0] * 5
print(zeros)  # [0, 0, 0, 0, 0]
```

---

## 2. List Indexing

List positions start at `0`.

```python
colors = ["red", "green", "blue", "yellow"]

print(colors[0])   # red
print(colors[2])   # blue
print(colors[-1])  # yellow
print(colors[-2])  # blue
```

```text
Index:       0       1       2        3
Colors:   ["red", "green", "blue", "yellow"]
Negative:   -4      -3      -2       -1
```

### IndexError

An index outside the list range raises `IndexError`.

```python
items = [10, 20, 30]

# print(items[3])  # IndexError: list index out of range
# print(items[-4]) # IndexError: list index out of range
```

---

## 3. Changing List Items

### Change one item

```python
colors = ["red", "green", "blue"]
colors[1] = "yellow"

print(colors)  # ['red', 'yellow', 'blue']
```

### Change multiple items

```python
numbers = [1, 2, 3, 4, 5]
numbers[1:4] = [20, 30, 40]

print(numbers)  # [1, 20, 30, 40, 5]
```

The replacement list length can be different from the sliced section.

```python
numbers = [1, 2, 3, 4]
numbers[1:3] = [10, 20, 30, 40]

print(numbers)  # [1, 10, 20, 30, 40, 4]
```

---

## 4. List Slicing

Slicing returns a new list.

Syntax:

```python
list[start:stop:step]
```

- `start` is included.
- `stop` is excluded.
- `step` is optional.

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7]

print(numbers[1:5])    # [1, 2, 3, 4]
print(numbers[:4])     # [0, 1, 2, 3]
print(numbers[4:])     # [4, 5, 6, 7]
print(numbers[::2])    # [0, 2, 4, 6]
print(numbers[1::2])   # [1, 3, 5, 7]
print(numbers[::-1])   # [7, 6, 5, 4, 3, 2, 1, 0]
print(numbers[-3:])    # [5, 6, 7]
```

---

## 5. Adding Items

### append(): add to the end

```python
fruits = ["apple", "banana"]
fruits.append("mango")

print(fruits)  # ['apple', 'banana', 'mango']
```

### insert(): add at a position

```python
fruits = ["apple", "mango"]
fruits.insert(1, "banana")

print(fruits)  # ['apple', 'banana', 'mango']
```

### extend(): add all items from an iterable

```python
numbers = [1, 2]
numbers.extend([3, 4])
numbers.extend(range(5, 7))

print(numbers)  # [1, 2, 3, 4, 5, 6]
```

### `append()` vs `extend()`

```python
list1 = [1, 2]
list1.append([3, 4])
print(list1)  # [1, 2, [3, 4]]

list2 = [1, 2]
list2.extend([3, 4])
print(list2)  # [1, 2, 3, 4]
```

---

## 6. Removing Items

### remove(): remove the first matching value

```python
fruits = ["apple", "banana", "mango", "banana"]
fruits.remove("banana")

print(fruits)  # ['apple', 'mango', 'banana']
```

If the value does not exist, `remove()` raises `ValueError`.

### pop(): remove and return an item

```python
fruits = ["apple", "banana", "mango"]

last = fruits.pop()
print(last)     # mango
print(fruits)   # ['apple', 'banana']

first = fruits.pop(0)
print(first)    # apple
print(fruits)   # ['banana']
```

Calling `pop()` on an empty list raises `IndexError`.

### del: delete an item or slice

```python
numbers = [10, 20, 30, 40, 50]

del numbers[1]
print(numbers)  # [10, 30, 40, 50]

del numbers[1:3]
print(numbers)  # [10, 50]
```

### clear(): remove every item

```python
numbers = [1, 2, 3]
numbers.clear()

print(numbers)  # []
```

---

## 7. Searching and Counting

### Membership: `in` and `not in`

```python
colors = ["red", "green", "blue"]

print("red" in colors)       # True
print("yellow" in colors)    # False
print("yellow" not in colors)  # True
```

### index(): find the first position

```python
numbers = [10, 20, 30, 20]

print(numbers.index(20))  # 1
print(numbers.index(20, 2))  # 3
```

If no match is found, `index()` raises `ValueError`.

### count(): count matching items

```python
numbers = [1, 2, 2, 3, 2]

print(numbers.count(2))  # 3
print(numbers.count(10)) # 0
```

---

## 8. Iterating Over Lists

### Using `for`

```python
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)
```

### Using an index

```python
fruits = ["apple", "banana", "mango"]

for i in range(len(fruits)):
    print(i, fruits[i])
```

### Using `enumerate()`

```python
fruits = ["apple", "banana", "mango"]

for index, fruit in enumerate(fruits):
    print(index, fruit)
```

`enumerate()` can also begin at another number:

```python
for position, fruit in enumerate(fruits, start=1):
    print(position, fruit)
```

---

## 9. Sorting and Reversing

### sort(): sort the original list

```python
numbers = [4, 1, 3, 2]
numbers.sort()

print(numbers)  # [1, 2, 3, 4]
```

### Descending sort

```python
numbers = [4, 1, 3, 2]
numbers.sort(reverse=True)

print(numbers)  # [4, 3, 2, 1]
```

### sorted(): return a sorted new list

```python
numbers = [4, 1, 3, 2]
new_numbers = sorted(numbers)

print(numbers)      # [4, 1, 3, 2]
print(new_numbers)  # [1, 2, 3, 4]
```

### reverse(): reverse the original list

```python
numbers = [1, 2, 3, 4]
numbers.reverse()

print(numbers)  # [4, 3, 2, 1]
```

### Sorting by a custom key

```python
words = ["python", "AI", "data", "code"]
words.sort(key=len)

print(words)  # ['AI', 'data', 'code', 'python']
```

---

## 10. Copying Lists

### Assignment does not copy

```python
list1 = [1, 2, 3]
list2 = list1

list2.append(4)

print(list1)  # [1, 2, 3, 4]
print(list2)  # [1, 2, 3, 4]
```

Both variables refer to the same list object.

### Shallow copy

Use `copy()`, slicing, or `list()`:

```python
original = [1, 2, 3]

a = original.copy()
b = original[:]
c = list(original)

a.append(4)

print(original)  # [1, 2, 3]
print(a)         # [1, 2, 3, 4]
```

For nested lists, a shallow copy does not copy the inner lists.

```python
original = [[1, 2], [3, 4]]
copied = original.copy()

copied[0][0] = 100

print(original)  # [[100, 2], [3, 4]]
print(copied)    # [[100, 2], [3, 4]]
```

### Deep copy

Use `copy.deepcopy()` when nested objects must also be copied.

```python
import copy

original = [[1, 2], [3, 4]]
copied = copy.deepcopy(original)

copied[0][0] = 100

print(original)  # [[1, 2], [3, 4]]
print(copied)    # [[100, 2], [3, 4]]
```

---

## 11. Nested Lists

A nested list is a list stored inside another list.

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])     # [1, 2, 3]
print(matrix[1][2])  # 6
```

Iterate through nested lists:

```python
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()
```

---

## 12. List Comprehension

List comprehension creates a new list with compact syntax.

```python
squares = [number ** 2 for number in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]
```

Syntax:

```python
[expression for item in iterable]
[expression for item in iterable if condition]
```

### With a condition

```python
even_numbers = [number for number in range(11) if number % 2 == 0]
print(even_numbers)  # [0, 2, 4, 6, 8, 10]
```

### Transform strings

```python
words = ["python", "java", "data"]
capitalized = [word.capitalize() for word in words]

print(capitalized)  # ['Python', 'Java', 'Data']
```

### Nested comprehension

```python
matrix = [[row * 3 + column for column in range(1, 4)] for row in range(3)]
print(matrix)
```

Output:

```text
[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
```

The equivalent `for` loop would be:

```python
result = []
for row in range(3):
    current_row = []
    for column in range(1, 4):
        current_row.append(row * 3 + column)
    result.append(current_row)
```

---

## 13. Joining, Splitting, and Combining Lists

### Joining strings

```python
words = ["Python", "is", "easy"]
sentence = " ".join(words)

print(sentence)  # Python is easy
```

### Splitting a string

```python
sentence = "Python is easy"
words = sentence.split()

print(words)  # ['Python', 'is', 'easy']
```

### Combining lists

```python
a = [1, 2]
b = [3, 4]

combined = a + b
print(combined)  # [1, 2, 3, 4]
```

With `+=`, the original list is extended:

```python
a = [1, 2]
a += [3, 4]
print(a)  # [1, 2, 3, 4]
```

### Combining with `zip()`

```python
names = ["Anil", "Ravi", "Sunita"]
scores = [85, 90, 88]

pairs = list(zip(names, scores))
print(pairs)
# [('Anil', 85), ('Ravi', 90), ('Sunita', 88)]
```

---

## 14. Useful Built-in Functions

```python
numbers = [12, 4, 27, 8]

print(len(numbers))  # 4
print(max(numbers))  # 27
print(min(numbers))  # 4
print(sum(numbers))  # 51
print(sum(numbers) / len(numbers))  # 12.75
```

Convert an iterable to a list:

```python
print(list("hello"))       # ['h', 'e', 'l', 'l', 'o']
print(list(range(1, 5)))   # [1, 2, 3, 4]
print(tuple([1, 2, 3]))    # (1, 2, 3)
```

---

## 15. Unpacking Lists

```python
numbers = [10, 20, 30]
a, b, c = numbers

print(a)  # 10
print(b)  # 20
print(c)  # 30
```

### Extended unpacking

```python
numbers = [1, 2, 3, 4, 5]

first, *middle, last = numbers

print(first)   # 1
print(middle)  # [2, 3, 4]
print(last)    # 5
```

---

## 16. Duplicates

Lists preserve duplicate values.

```python
numbers = [1, 2, 2, 3, 3, 3]
print(numbers.count(3))  # 3
```

Remove duplicates while preserving order:

```python
numbers = [1, 2, 2, 3, 1, 4]
unique = list(dict.fromkeys(numbers))

print(unique)  # [1, 2, 3, 4]
```

Remove duplicates with a set:

```python
numbers = [1, 2, 2, 3, 1]
unique = list(set(numbers))
print(unique)
```

This set method does not preserve the original order.

---

## 17. Aliasing and Identity

Use `is` to check whether two variables refer to the same object.

```python
list1 = [1, 2, 3]
list2 = list1
list3 = list1.copy()

print(list1 is list2)  # True
print(list1 is list3)  # False
print(list1 == list3)  # True
```

Use `==` to compare values and `is` to compare object identity.

---

## 18. Common List Patterns

### Find even numbers

```python
numbers = [1, 2, 3, 4, 5, 6]
even = [number for number in numbers if number % 2 == 0]

print(even)  # [2, 4, 6]
```

### Add values from two lists

```python
a = [10, 20, 30]
b = [1, 2, 3]
total = [x + y for x, y in zip(a, b)]

print(total)  # [11, 22, 33]
```

### Flatten a nested list

```python
nested = [[1, 2], [3, 4], [5]]
flat = [item for sublist in nested for item in sublist]

print(flat)  # [1, 2, 3, 4, 5]
```

### Filter and transform

```python
numbers = [1, 2, 3, 4, 5]
result = [number * 10 for number in numbers if number > 2]

print(result)  # [30, 40, 50]
```

---

## 19. Difference Between Lists and Tuples

| Feature | List | Tuple |
|---|---|---|
| Syntax | `[1, 2, 3]` | `(1, 2, 3)` |
| Mutable | Yes | No |
| Changing items | Allowed | Not allowed |
| Typical use | Data that may change | Fixed or protected data |

```python
values = [1, 2, 3]
values.append(4)

coordinates = (10, 20)
# coordinates.append(30)  # Error: tuples do not have append()
```

---

## 20. Complete Example

```python
# Create a list
marks = [78, 91, 84, 67, 91]

# Add an item
marks.append(88)

# Remove the first 91
marks.remove(91)

# Sort the list
marks.sort()

# Calculate results
highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)

print("Marks:", marks)
print("Highest:", highest)
print("Lowest:", lowest)
print("Average:", average)
```

Possible output:

```text
Marks: [67, 78, 84, 88, 91]
Highest: 91
Lowest: 67
Average: 81.6
```