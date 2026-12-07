name = "Mahesh Ch"
age = 25
is_student = True
float_number = 3.14
MAX_USERS = 100
MAX_USERS = 200
full_name, age, city = "Mahesh Chejarla", 36, "Hyderabad"


print("Hello, World!")
print(type(name))
print(type(age))
print(type(is_student))
print(type(float_number))

print(name)
print(age)
print(f"Name: {name}, Age: {age}")

x = "10"
y = int(x)
print(x == y)  # This will print False because x is a string and y is an integer


if x == str(y):
    print("x and y are equal when y is converted to string.")

if age == 25:
    print("Age is 25.")


a  = 2
b = 3
print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(a / b)  # Division
print(a // b)  # Floor Division
print(a % b)  # Modulus
print(a ** b)  # Exponentiation