# For and While Loops, Break and Continue
"""
Use a for loop when iterating over a collection or a known range of values.
Use a while loop when repeating an action until a condition changes.
"""

# A for loop is useful when the number of iterations is known
print("For loop:")
for number in range(1, 6):
    print(number)
# 1 2 3 4 5

# A while loop is useful when a condition controls the repetition
print("While loop:")
number = 1
while number <= 5:
    print(number)
    number += 1
# 1 2 3 4 5

# Iterating over a collection with a for loop
tasks = ["study", "practice", "review"]
for task in tasks:
    print(f"Task: {task}")

# Processing the same collection with a while loop
index = 0
while index < len(tasks):
    print(f"Task: {tasks[index]}")
    index += 1

# break in a for loop - stop when the target is found
numbers = [4, 8, 15, 16, 23, 42]
for number in numbers:
    if number == 16:
        print("Found 16")
        break
    print(f"Checking {number}")
# Checking 4
# Checking 8
# Checking 15
# Found 16

# break in a while loop - stop when a condition is met
number = 1
while number <= 10:
    if number == 5:
        print("Stopping at 5")
        break
    print(number)
    number += 1
# 1 2 3 4
# Stopping at 5

# continue in a for loop - skip even numbers
for number in range(1, 7):
    if number % 2 == 0:
        continue
    print(number)
# 1 3 5

# continue in a while loop - skip a selected value
number = 0
while number < 6:
    number += 1
    if number == 3:
        continue
    print(number)
# 1 2 4 5 6

# Combining break and continue
for number in range(1, 11):
    if number == 3:
        continue
    if number == 8:
        break
    print(number)
# 1 2 4 5 6 7

# for-else: else runs when the loop completes without break
search_value = 7
for number in [1, 3, 5, 9]:
    if number == search_value:
        print("Value found")
        break
else:
    print("Value not found")
# Value not found

# while-else: else runs when the loop completes without break
attempts = 0
while attempts < 3:
    if attempts == 99:
        break
    print("Trying...")
    attempts += 1
else:
    print("All attempts completed")

# Nested loops with break
for row in range(1, 4):
    for column in range(1, 4):
        if row == 2 and column == 2:
            print("Nested loop stopped")
            break
        print(f"({row}, {column})")

# Calculate a total with a for loop
prices = [10, 20, 15]
total = 0
for price in prices:
    total += price
print(f"Total: {total}")
# Total: 45

# The same calculation with a while loop
total = 0
index = 0
while index < len(prices):
    total += prices[index]
    index += 1
print(f"Total: {total}")
# Total: 45
