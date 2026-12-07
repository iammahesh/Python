# List
"""
    a list is a collection which is ordered and changeable. In Python lists are written with square brackets.
    - is a mutable data type, which means you can change its content without changing its identity.
    - allows duplicate members.
    - can contain different data types.
    - can be nested, meaning you can have lists within lists.
    - supports various methods for adding, removing, and manipulating elements.
    - can be iterated over using loops.
    - can be sliced to create sublists.
    - can be used to store a collection of items, such as numbers, strings, or even other lists.
    - can be used in various applications, such as data analysis, machine learning, and web development.
    - can be used to implement various data structures, such as stacks, queues, and linked lists.
    - can be used to store and manipulate data in a variety of formats, such as JSON, CSV, and XML.
"""

list1 = [1, 2, 3, 4, 5]  # List of integers
list2 = ["apple", "banana", "cherry"]  # List of strings
list3 = [1, "apple", 3.14, True]  # List of mixed data types
list4 = [[1, 2], [3, 4], [5, 6]]  # Nested list
list5 = []  # Empty list

# Key Operations:
# indexing, slicing, adding, removing, iterating, sorting, reversing, and checking membership.

# Indexing
print(list1[0])  # Output: 1
print(list2[1])  # Output: banana
print(list3[2])  # Output: 3.14
print(list4[0])  # Output: [1, 2]
# print(list5[0])  # Raises IndexError because list5 is empty
print(list1[-1])  # Output: 5
print(list2[-2])  # Output: banana
print(list3[-3])  # Output: apple
print(list4[-1])  # Output: [5, 6]

# Slicing
print(list1[1:4])  # Output: [2, 3, 4]
print(list2[:2])  # Output: ['apple', 'banana']
print(list3[::2])  # Output: [1, 3.14]
print(list4[1:])  # Output: [[3, 4], [5, 6]]
print(list5[:])  # Output: []
print(list1[::-1])  # Output: [5, 4, 3, 2, 1]
print(list2[1:])  # Output: ['banana', 'cherry']
print(list3[:-1])  # Output: [1, 'apple', 3.14]
print(list4[::2])  # Output: [[1, 2], [5, 6]]
print(list5[::])  # Output: []
print(list1[::3])  # Output: [1, 4]
print(list2[::2])  # Output: ['apple', 'cherry']

# Slicing with Step
print(list1[0:5:2])  # Output: [1, 3, 5]
print(list2[0:3:2])  # Output: ['apple', 'cherry']
print(list3[0:4:2])  # Output: [1, 3.14]
print(list4[0:3:2])  # Output: [[1, 2], [5, 6]]
print(list5[0:0:1])  # Output: []
print(list1[::2])  # Output: [1, 3, 5]

# Slicing with Negative Step
print(list1[4:0:-1])  # Output: [5, 4, 3, 2]
print(list2[2:0:-1])  # Output: ['cherry', 'banana']
print(list3[3:0:-1])  # Output: [True, 3.14, 'apple']
print(list4[2:0:-1])  # Output: [[5, 6], [3, 4]]
print(list5[0:0:-1])  # Output: []

# Slicing with Negative Indices
print(list1[-1:-6:-1])  # Output: [5, 4, 3, 2, 1]
print(list2[-1:-4:-1])  # Output: ['cherry', 'banana', 'apple']
print(list3[-1:-5:-1])  # Output: [True, 3.14, 'apple', 1]
print(list4[-1:-4:-1])  # Output: [[5, 6], [3, 4], [1, 2]]

# Slicing with Range of Indices
print(list1[1:4])  # Output: [2, 3, 4]
print(list2[0:2])  # Output: ['apple', 'banana']
print(list3[1:3])  # Output: ['apple', 3.14]
print(list4[0:2])  # Output: [[1, 2], [3, 4]]
print(list5[0:1])  # Output: []

# Scaling and Repeating Lists
print(list1 * 2)  # Output: [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
print(list2 * 3)  # Output: ['apple', 'banana', 'cherry', 'apple', 'banana', 'cherry', 'apple', 'banana', 'cherry']

# Scaling and Random Access
print(list1[2] * 3)  # Output: 9
print(list2[1] * 2)  # Output: 'bananabanana'


# Modification - Lists support methods like append(), insert(), extend(), remove(), pop(), clear(), sort(), reverse(), and copy() for modifying their contents.
list1[0] = 10  # Change the first element of list1 to 10
print(list1)  # Output: [10, 2, 3, 4, 5]
list2[1] = "blueberry"  # Change the second element of list2 to "blueberry"
print(list2)  # Output: ['apple', 'blueberry', 'cherry']

list3.append("new item")  # Add a new item to the end of list3
print(list3)  # Output: [1, 'apple', 3.14, True, 'new item']
list4.insert(1, [7, 8])  # Insert a new list at index 1 of list4
print(list4)  # Output: [[1, 2], [7, 8], [3, 4], [5, 6]]
list5.extend([1, 2, 3])  # Extend list5 with another list
print(list5)  # Output: [1, 2, 3]
list1.remove(3)  # Remove the first occurrence of 3 from list1
print(list1)  # Output: [10, 2, 4, 5]
list2.pop(1)  # Remove the item at index 1 from list2
print(list2)  # Output: ['apple', 'cherry']
list3.clear()  # Remove all items from list3
print(list3)  # Output: []  
list4.sort()  # Sort the items of list4 in ascending order
print(list4)  # Output: [[1, 2], [3, 4], [5, 6], [7, 8]]
list5.reverse()  # Reverse the items of list5
print(list5)  # Output: [3, 2, 1]
list1 = [10, 2, 4, 5]
# Update content of list1 using slicing
list1[1:3] = [20, 30]  # Update the second and third elements of list1 to 20 and 30
print(list1)  # Output: [10, 20, 30, 5]


# Searching & Organizing: Built-in methods like index(), count(), sort(), reverse(), and copy() 
list1 = [10, 20, 30, 5]
print(20 in list1)  # Output: True
print(50 not in list1)  # Output: True
list1.sort()  # Sort the items of list1 in ascending order
print(list1)  # Output: [5, 10, 20, 30]
list1.sort(reverse=True)  # Sort the items of list1 in descending order
print(list1)  # Output: [30, 20, 10, 5]
list1.reverse()  # Reverse the items of list1
print(list1)  # Output: [5, 10, 20, 30]

# index() - find the index of the first occurrence of a value
print(list1.index(20))  # Output: 2

# count() - count the number of times a value appears
list1.append(20)
print(list1.count(20))  # Output: 2

# copy() - create a shallow copy of the list
list6 = list1.copy()
print(list6)  # Output: [5, 10, 20, 30, 20]
list1 = [10, 20, 30, 5]
# Iteration
for item in list1:
    print(item)  # Output: 10, 20, 30, 5 (each on a new line)   
list2 = ["apple", "banana", "cherry"]
for index, item in enumerate(list2):
    print(f"Index: {index}, Item: {item}")  # Output: Index: 0, Item: apple ... (each on a new line)    


# Common Functions: Includes functions like len(), min(), max(), sum(), sorted(), and membership testing with in or not
list1 = [10, 20, 30, 5]
print(len(list1))  # Output: 4
print(min(list1))  # Output: 5
print(max(list1))  # Output: 30
print(sum(list1))  # Output: 65
print(sorted(list1))  # Output: [5, 10, 20, 30]
print(any([False, 0, "Python"]))  # Output: True
print(all([1, "Python", True]))  # Output: True
print(list((1, 2, 3)))  # Output: [1, 2, 3]
print(tuple(reversed(list1)))  # Output: (5, 30, 20, 10)

# Iteration & Nesting
#
