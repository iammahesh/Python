# In Python, range() is used to generate a sequence of numbers. It is commonly used in for loops.

# Syntax of range()
    # range(start, stop, step)
        # start – Starting number (default is 0).
        # stop – Ending limit (excluded from the sequence).
        # step – Difference between numbers (default is 1).

for i in range(5):
    print(i)

for i in range(1, 6):
    print(i)
    
for i in range(2, 11, 2):
    print(i)

for i in range(6, 1, -2):
    print(i)
    
total = 1
for i in range(1,11):
    total +=i
print(total)

# List
print(list(range(1,44, 5)))

fruits = ["Apple", "Banana", "Mango"]

for index in range(len(fruits)):
    print(index, fruits[index])
    
for i in range(1, 11):
    print(f"5 * {i} = {i * 5} \n")

for i in range(1, 6):
    print("*" * i + "\n")
    
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="" + "\n")
    print()