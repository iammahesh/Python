# While Loops
"""
A while loop repeats a block of code as long as its condition is True.

Always make sure the condition eventually becomes False, or use break to
avoid an infinite loop.
"""

# Basic while loop
count = 1
while count <= 5:
    print(count)
    count += 1
# 1 2 3 4 5

# Counting backwards
count = 5
while count > 0:
    print(count)
    count -= 1
# 5 4 3 2 1

# Use a while loop to process a list by index
fruits = ["apple", "banana", "cherry"]
index = 0
while index < len(fruits):
    print(fruits[index])
    index += 1

# break - stop the loop immediately
number = 1
while number <= 10:
    if number == 6:
        break
    print(number)
    number += 1
# 1 2 3 4 5

# continue - skip the current iteration
number = 0
while number < 6:
    number += 1
    if number == 3:
        continue
    print(number)
# 1 2 4 5 6

# pass - do nothing for the current block
number = 0
while number < 3:
    if number == 1:
        pass
    print(number)
    number += 1
# 0 1 2

# while-else - else runs when the loop finishes without break
number = 1
while number <= 3:
    if number == 99:
        break
    print(number)
    number += 1
else:
    print("Loop completed")
# 1 2 3
# Loop completed

# while-else with break
number = 1
while number <= 5:
    if number == 3:
        print("Stopped at 3")
        break
    number += 1
else:
    print("Loop completed")
# Stopped at 3

# Sentinel-style loop using a predefined sequence
commands = ["start", "status", "stop"]
position = 0
while position < len(commands):
    command = commands[position]
    print(f"Command: {command}")
    position += 1
    if command == "stop":
        break

# Nested while loops
row = 1
while row <= 2:
    column = 1
    while column <= 3:
        print(f"Row {row}, Column {column}")
        column += 1
    row += 1

# Build a list with a while loop
squares = []
number = 1
while number <= 5:
    squares.append(number**2)
    number += 1
print(squares)
# [1, 4, 9, 16, 25]
