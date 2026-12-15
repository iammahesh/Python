"""Examples of Python's main operator categories."""


# Arithmetic operators
first = 10
second = 3

print("Arithmetic operators")
print("addition:", first + second)          # 13
print("subtraction:", first - second)       # 7
print("multiplication:", first * second)    # 30
print("division:", first / second)          # 3.333...
print("floor division:", first // second)   # 3
print("remainder:", first % second)         # 1
print("exponentiation:", first ** second)   # 1000


# Assignment operators
print("\nAssignment operators")
count = 10
count += 2
print("after += 2:", count)  # 12
count -= 3
print("after -= 3:", count)  # 9
count *= 2
print("after *= 2:", count)  # 18
count //= 4
print("after //= 4:", count)  # 4


# Comparison operators
print("\nComparison operators")
score = 85
print("score == 85:", score == 85)  # True
print("score != 100:", score != 100)  # True
print("score > 80:", score > 80)  # True
print("score <= 100:", score <= 100)  # True
print("score is in range:", 0 <= score <= 100)  # True


# Logical operators
print("\nLogical operators")
age = 20
has_ticket = True
print("adult with ticket:", age >= 18 and has_ticket)  # True
print("child or has ticket:", age < 18 or has_ticket)  # True
print("ticket is missing:", not has_ticket)  # False


# Bitwise operators operate on the bits of integers.
print("\nBitwise operators")
left = 0b1100  # 12
right = 0b1010  # 10
print("AND:", bin(left & right))  # 0b1000
print("OR:", bin(left | right))  # 0b1110
print("XOR:", bin(left ^ right))  # 0b110
print("inversion of 5:", ~5)  # -6
print("left shift:", 5 << 1)  # 10
print("right shift:", 5 >> 1)  # 2


# Membership operators check for an item or substring.
print("\nMembership operators")
colors = ["red", "green", "blue"]
print("green is a color:", "green" in colors)  # True
print("purple is missing:", "purple" not in colors)  # True
print("'py' is in 'python':", "py" in "python")  # True


# Identity checks whether two variables refer to the same object.
print("\nIdentity operators")
first_list = [1, 2, 3]
second_list = [1, 2, 3]
same_list = first_list
print("lists have equal values:", first_list == second_list)  # True
print("lists are the same object:", first_list is second_list)  # False
print("alias is the same object:", first_list is same_list)  # True
result = None
print("result is None:", result is None)  # True


# Parentheses can make precedence clear.
print("\nOperator precedence")
print("2 + 3 * 4:", 2 + 3 * 4)  # 14: multiplication first
print("(2 + 3) * 4:", (2 + 3) * 4)  # 20: parentheses first


# Short-circuit evaluation skips the right side when it cannot affect the result.
print("\nShort-circuit evaluation")
username = ""
if username and username[0].isalpha():
    print("username starts with a letter")
else:
    print("username is empty or does not start with a letter")


# Practical example: calculate whether an order qualifies for free shipping.
print("\nPractical example")
order_total = 64.50
free_shipping_limit = 50
is_delivery_available = True

qualifies_for_free_shipping = (
    is_delivery_available and order_total >= free_shipping_limit
)
print("qualifies for free shipping:", qualifies_for_free_shipping)  # True
