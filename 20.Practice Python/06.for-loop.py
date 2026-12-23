name = "Python"
numbers = {10, 20, 30, 40}  # set
fruits = ["Apple", "Banana", "Mango", "Orange"]  # list
colors = ("Red", "Green", "Blue")  # tuple
user = {
    "name": "Python",
    "age": 30,
    "course": "Data Science",
    "grade": "A",
}  # Dictionary

for i in numbers:
    print(i)

print("=================")

for fruit in fruits:
    print(fruit)
print("=================")

for u in user:
    print(user[u])
print("=================")

for character in name:
    print(character)
print("=================")

for color in colors:
    print(color)

print("=======key==========")
for key in user.keys():
    print(key)

print("=======value==========")
for value in user.values():
    print(value)

print("========key, value=========")
# .items() is especially useful when processing API response dictionaries or configuration data.
for key, value in user.items():
    print(f"{key}: {value}")

print("=================")

for i in range(5):  # range(stop)
    print(i)
print("=================")

for i in range(1, 6):  # range(start, stop)
    print(i)

print(i)

for i in range(2, 11, 2):  # range(start, stop, step)
    print(i)

print("=================")

for i in range(5, 0, -1):  # Reverse loop
    print(i)

print("=================")

# "break" immediately terminates the nearest enclosing loop.
for i in range(1, 10):
    if i == 5:
        break

    print(i)

print("=================")

# "continue" skips the remaining statements in the current iteration and moves to the next iteration.
for i in range(1, 6):
    if i == 3:
        continue

    print(i)

print("=================")

# "pass" is a null statement. It does nothing when executed and is used as a placeholder where Python requires a statement.
# Unlike "break" and "continue", "pass" does not change loop execution.
for i in range(1, 6):
    if i == 3:
        pass

    print(i)


print("=================")

for i in range(1, 6):
    if i == 3:
        break

    print(i)
else:
    print("Loop completed")


print("=================")

users = ["Ravi", "Kiran", "Mahesh", "Arjun"]

target = "Mahesh"
# The "else" block executes when the loop finishes normally, meaning it was not terminated by break.
for user in users:
    if user == target:
        print("User found:", user)
        break
else:
    print("User not found")



print("=================")

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

print("=====without enumerate============")

fruits = ["Apple", "Banana", "Mango"]

for i in range(len(fruits)):
    print(i, fruits[i])

print("=======enumerate==========")
fruits = ["Apple", "Banana", "Mango"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

print("=======enumerate==start index 1========")

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

print("=================")
number = input("Enter number: ")
for i in range(1, 11):
    print(f"{number} x {i} = {int(number) * i}")

print("=================")

for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")

    print()

print("========Shopping Cart=========")
cart = [
    {"name": "Laptop", "price": 50000, "quantity": 1},
    {"name": "Mouse", "price": 1000, "quantity": 2},
    {"name": "Keyboard", "price": 2000, "quantity": 1}
]

total = 0

for item in cart:
    item_total = item["price"] * item["quantity"]

    print(
        f'{item["name"]} - '
        f'{item["quantity"]} x {item["price"]} = {item_total}'
    )

    total += item_total

print("--------------------")
print("Grand Total:", total)