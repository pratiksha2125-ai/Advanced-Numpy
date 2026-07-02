📌 Project Title

NumPy Array Operations in Python

📖 Description

This project demonstrates some of the most commonly used NumPy array operations. It covers deleting elements, inserting values, concatenating arrays, and splitting arrays in both 1D and 2D formats.

📚 Topics Covered
Delete elements from a 1D array
Delete rows/columns from a 2D array
Insert elements into a 1D array
Insert rows/columns into a 2D array
Concatenate arrays
Split arrays into multiple parts
🛠 Requirements
Python 3.x
NumPy

Install NumPy:

pip install numpy
1. Delete Elements (1D Array)
Function
numpy.delete()
Purpose

Removes an element from a specified index in a 1D array.

Example
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

result = np.delete(arr, 2)

print(result)
Output
[10 20 40 50]
2. Delete Row/Column (2D Array)
Delete Row
import numpy as np

arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])

result = np.delete(arr, 1, axis=0)

print(result)
Output
[[1 2 3]
 [7 8 9]]
Delete Column
result = np.delete(arr, 0, axis=1)

print(result)
Output
[[2 3]
 [5 6]
 [8 9]]
3. Insert Element (1D Array)
Function
numpy.insert()
Purpose

Adds an element at a specified position.

Example
import numpy as np

arr = np.array([1,2,4,5])

result = np.insert(arr, 2, 3)

print(result)
Output
[1 2 3 4 5]
4. Insert Row/Column (2D Array)
Insert Row
import numpy as np

arr = np.array([[1,2],
                [5,6]])

result = np.insert(arr, 1, [3,4], axis=0)

print(result)
Output
[[1 2]
 [3 4]
 [5 6]]
Insert Column
result = np.insert(arr, 1, [9,9], axis=1)

print(result)
Output
[[1 9 2]
 [5 9 6]]
5. Concatenate Arrays
Function
numpy.concatenate()
Purpose

Joins two or more arrays together.

Example (1D)
import numpy as np

a = np.array([1,2,3])
b = np.array([4,5,6])

result = np.concatenate((a,b))

print(result)
Output
[1 2 3 4 5 6]
Example (2D)
a = np.array([[1,2],
              [3,4]])

b = np.array([[5,6],
              [7,8]])

result = np.concatenate((a,b), axis=0)

print(result)
Output
[[1 2]
 [3 4]
 [5 6]
 [7 8]]
6. Splitting Arrays
Function
numpy.split()
Purpose

Splits an array into equal parts.

Example (1D)
import numpy as np

arr = np.array([10,20,30,40,50,60])

result = np.split(arr, 3)

print(result)
Output
[array([10,20]),
 array([30,40]),
 array([50,60])]
Example (2D)
arr = np.array([[1,2],
                [3,4],
                [5,6],
                [7,8]])

result = np.split(arr, 2)

print(result)
Output
[array([[1,2],
       [3,4]]),

 array([[5,6],
       [7,8]])]
📋 Functions Summary
Function	Purpose
np.delete()	Deletes elements, rows, or columns
np.insert()	Inserts elements, rows, or columns
np.concatenate()	Combines multiple arrays
np.split()	Splits an array into equal parts
🎯 Learning Outcomes

After completing this project, you will be able to:

Create NumPy arrays
Delete elements, rows, and columns
Insert elements, rows, and columns
Concatenate multiple arrays
Split arrays into smaller arrays
Work efficiently with both 1D and 2D arrays
👩‍💻 Author

Pratiksha Pasarge

Course: Diploma in Computer Engineering
Language: Python
Library: NumPy
