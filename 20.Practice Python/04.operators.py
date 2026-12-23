"""Examples of Python's main operator categories."""


# 1. Arithmetic operators
first = 10
second = 3

print("Arithmetic operators")
print("first = 10")
print("second = 3")

print("addition (first + second):", first + second)          # 13
print("subtraction (first - second):", first - second)       # 7
print("multiplication (first * second):", first * second)    # 30
print("division (first / second):", first / second)       # 3.333...
print("floor division (first // second):", first // second)  # 3
print("remainder (first % second):", first % second)         # 1
print("exponentiation (first ** second):", first ** second)  # 1000


# 2. Assignment operators
print("\nAssignment operators")
count = 10
print("count = 10")
count += 2
print("after += 2:", count)   # 12
count -= 3
print("after -= 3:", count)   # 9
count *= 2
print("after *= 2:", count)   # 18
count //= 4
print("after //= 4:", count)  # 4


# 3. Comparison operators
print("\nComparison operators")
score = 85
print("score = 85")

print("score == 85:", score == 85)             # True
print("score != 100:", score != 100)           # True
print("score > 80:", score > 80)               # True
print("score <= 100:", score <= 100)           # True
print("score is in range:", 0 <= score <= 100) # True


# 4. Logical operators
print("\nLogical operators")
age = 20
has_ticket = True
print("adult with ticket:", age >= 18 and has_ticket)  # True
print("child or has ticket:", age < 18 or has_ticket)  # True
print("ticket is missing:", not has_ticket)            # False


# 5. Bitwise operators (operate on the bits of integers)
print("\nBitwise operators")
left = 0b1100   # 12
right = 0b1010  # 10
print("AND:", bin(left & right))    # 0b1000
print("OR:", bin(left | right))     # 0b1110
print("XOR:", bin(left ^ right))    # 0b110
print("inversion of 5:", ~5)        # -6
print("left shift:", 5 << 1)        # 10
print("right shift:", 5 >> 1)       # 2


# 6. Membership operators (check for an item or substring)
print("\nMembership operators")
colors = ["red", "green", "blue"]
print("green is a color:", "green" in colors)       # True
print("purple is missing:", "purple" not in colors) # True
print("'py' is in 'python':", "py" in "python")    # True


# 7. Identity operators (check whether two variables refer to the same object)
print("\nIdentity operators")
first_list = [1, 2, 3]
second_list = [1, 2, 3]
same_list = first_list
print("lists have equal values:", first_list == second_list)    # True
print("lists are the same object:", first_list is second_list)  # False
print("alias is the same object:", first_list is same_list)     # True
result = None
print("result is None:", result is None)                        # True


# 8. Operator precedence
print("\nOperator precedence")
print("2 + 3 * 4:", 2 + 3 * 4)      # 14 (multiplication first)
print("(2 + 3) * 4:", (2 + 3) * 4)  # 20 (parentheses first)


# 9. Short-circuit evaluation
print("\nShort-circuit evaluation")
username = ""
if username and username[0].isalpha():
    print("username starts with a letter")
else:
    print("username is empty or does not start with a letter")


# 10. Practical example: free shipping check
print("\nPractical example: Free shipping")
order_total = 64.50
free_shipping_limit = 50
is_delivery_available = True

qualifies_for_free_shipping = (
    is_delivery_available and order_total >= free_shipping_limit
)
print("qualifies for free shipping:", qualifies_for_free_shipping)  # True


# 11. Practical example: bitwise permission flags
print("\nPractical example: Bitwise permission flags")
READ = 1    # 001
WRITE = 2   # 010
DELETE = 4  # 100

user_permissions = READ | WRITE            # 3 (011)
admin_permissions = READ | DELETE          # 5 (101)
guest_permissions = READ                   # 1 (001)
root_permissions = READ | WRITE | DELETE   # 7 (111)

print("user_permissions:", user_permissions)
print("admin_permissions:", admin_permissions)
print("guest_permissions:", guest_permissions)
print("root_permissions:", root_permissions)

can_read = bool(admin_permissions & READ)      # True
can_write = bool(admin_permissions & WRITE)    # False
can_delete = bool(admin_permissions & DELETE)  # True

print("admin can_read:", can_read)
print("admin can_write:", can_write)
print("admin can_delete:", can_delete)


# 12. Additional quick checks
print("\nAdditional quick checks")
print("10 == 10.0:", 10 == 10.0)  # True
print("5 & 3:", 5 & 3)            # 1
print("5 | 3:", 5 | 3)            # 7