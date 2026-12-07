# Operators
    # Arithmetic Operators
        # Addition: +
        # Subtraction: -
        # Multiplication: *
        # Division: /
        # Floor Division: //
        # Modulus: %
        # Exponentiation: **
    # Comparison Operators
        # Equal: ==
        # Not Equal: !=
        # Greater Than: >
        # Less Than: <
        # Greater Than or Equal To: >=
        # Less Than or Equal To: <=
    # Logical Operators
        # And: and
        # Or: or
        # Not: not
    # Assignment Operators
        # Assign: =
        # Add and Assign: +=
        # Subtract and Assign: -=
        # Multiply and Assign: *=
        # Divide and Assign: /=
        # Floor Divide and Assign: //=
        # Modulus and Assign: %=
        # Exponentiate and Assign: **=
    # Bitwise Operators
        # And: &
        # Or: |
        # Not: ~
    # XOR: ^
    # Left Shift: <<
    # Right Shift: >>
    # Membership Operators
        # In: in
        # Not In: not in
    # Identity Operators
        # Is: is
        # Is Not: is not


# Example usage of operators
# Arithmetic Operators
a = 10
b = 3
print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(a / b)  # Division
print(a // b)  # Floor Division
print(a % b)  # Modulus
print(a ** b)  # Exponentiation 

# Comparison Operators
x = 5
y = 10
print(x == y)  # Equal
print(x != y)  # Not Equal
print(x > y)  # Greater Than
print(x < y)  # Less Than
print(x >= y)  # Greater Than or Equal To
print(x <= y)  # Less Than or Equal To 

# Logical Operators
p = True
q = False
print(p and q)  # And
print(p or q)  # Or         
print(not p)  # Not

# Assignment Operators
c = 5
c += 2  # Add and Assign
print(c)  # Output: 7
c -= 3  # Subtract and Assign
print(c)  # Output: 4
c *= 2  # Multiply and Assign
print(c)  # Output: 8
c /= 4  # Divide and Assign
print(c)  # Output: 2.0

# Bitwise Operators
m = 5  # Binary: 0101
n = 3  # Binary: 0011
print(m & n)  # Bitwise AND: 0101 & 0011 = 0001 (1)
print(m | n)  # Bitwise OR: 0101 | 0011 = 0111 (7)
print(m ^ n)  # Bitwise XOR: 0101 ^ 0011 = 0110 (6)
print(~m)  # Bitwise NOT: ~0101 = 1010 (-6 in two's complement)

# Membership Operators
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)  # True
print("grape" not in fruits)  # True   

# Identity Operators
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(a is b)  # True (a and b refer to the same object)
print(a is c)  # False (a and c refer to different objects)


